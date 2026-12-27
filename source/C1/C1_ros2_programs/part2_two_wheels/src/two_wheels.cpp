// A driver for two wheels that ros2_control can load. Lecture C1, part 2, C1.G10.
// There is no real motor board here: Board pretends to be one, with wheels that need 50 ms to follow a command.
#include <cmath>
#include <string>
#include <vector>

#include "hardware_interface/system_interface.hpp"
#include "pluginlib/class_list_macros.hpp"

namespace two_wheels {

struct Board {                                   // stands for the cable and the motor board behind it
  std::vector<double> speed, angle, wanted;
  double seconds = 0;
  bool exchange(double dt, double fail_at) {     // send the wanted speeds, get the measured values; false: no answer
    seconds += dt;
    for (size_t i = 0; i < speed.size(); i++) {
      speed[i] += (wanted[i] - speed[i]) * (1 - std::exp(-dt / 0.05));
      angle[i] += speed[i] * dt;
    }
    return fail_at <= 0 || seconds < fail_at;
  }
};

class TwoWheels : public hardware_interface::SystemInterface {
 public:
  using Result = hardware_interface::CallbackReturn;
  using Answer = hardware_interface::return_type;

  Result on_init(const hardware_interface::HardwareComponentInterfaceParams &params) override {
    if (SystemInterface::on_init(params) != Result::SUCCESS) return Result::ERROR;
    const auto &p = info_.hardware_parameters;   // the <param> lines of the robot description
    if (p.count("fail_at")) fail_at_ = std::stod(p.at("fail_at"));
    return Result::SUCCESS;
  }
  Result on_configure(const rclcpp_lifecycle::State &) override {     // open the port, ask the board for its version
    board_.speed.assign(info_.joints.size(), 0.0);
    board_.angle = board_.wanted = board_.speed;
    return Result::SUCCESS;
  }
  Result on_activate(const rclcpp_lifecycle::State &) override {      // from now on the wheels may turn: start with zero
    for (const auto &j : info_.joints) {
      set_command(j.name + "/velocity", 0.0);
      set_state(j.name + "/velocity", 0.0);
      set_state(j.name + "/position", 0.0);
    }
    return Result::SUCCESS;
  }
  Result on_deactivate(const rclcpp_lifecycle::State &) override {    // the wheels must stand after this
    for (auto &w : board_.wanted) w = 0;
    return Result::SUCCESS;
  }
  Answer read(const rclcpp::Time &, const rclcpp::Duration &period) override {
    if (!board_.exchange(period.seconds(), fail_at_)) return Answer::ERROR;
    for (size_t i = 0; i < info_.joints.size(); i++) {
      set_state(info_.joints[i].name + "/velocity", board_.speed[i]);
      set_state(info_.joints[i].name + "/position", board_.angle[i]);
    }
    return Answer::OK;
  }
  Answer write(const rclcpp::Time &, const rclcpp::Duration &) override {
    for (size_t i = 0; i < info_.joints.size(); i++) {
      const double w = get_command<double>(info_.joints[i].name + "/velocity");
      board_.wanted[i] = std::isfinite(w) ? w : 0.0;                  // never pass on "nan"
    }
    return Answer::OK;
  }

 private:
  Board board_;
  double fail_at_ = 0;
};

}  // namespace two_wheels
PLUGINLIB_EXPORT_CLASS(two_wheels::TwoWheels, hardware_interface::SystemInterface)
