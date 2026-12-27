/* The program for the small computer near the motor: a watchdog that needs no network. Lecture C1, part 2, C1.G15.
   It uses rclc, the same library as micro-ROS, so it can be tried on a laptop with ROS 2 (build it with colcon, like any other package).
   On a chip, set_motors() would write to the motor driver and the clock would be the clock of the chip. */
#include <geometry_msgs/msg/twist.h>
#include <rclc/executor.h>
#include <rclc/rclc.h>
#include <stdio.h>

static geometry_msgs__msg__Twist command;
static int64_t last_ms = 0;
static float v = 0, w = 0;
static int stopped = 1;

static int64_t now_ms(void) {
  rcutils_time_point_value_t t;
  (void)!rcutils_steady_time_now(&t);
  return t / 1000000;
}
static void set_motors(float v_, float w_) { v = v_; w = w_; }

static void on_command(const void *msg) {              /* called when a command arrives */
  const geometry_msgs__msg__Twist *m = msg;
  last_ms = now_ms();
  if (stopped) printf("%lld ms: command, driving with %.2f m/s\n", (long long)last_ms, m->linear.x);
  stopped = 0;
  set_motors((float)m->linear.x, (float)m->angular.z);
}
/* Lyrical: three arguments. Older versions of ROS 2 have only the first two. */
static void on_timer(rcl_timer_t *timer, int64_t since_last, uintptr_t user_data) {  /* every 20 ms, with or without a network */
  (void)timer; (void)since_last; (void)user_data;
  if (!stopped && now_ms() - last_ms > 300) {
    set_motors(0, 0);
    stopped = 1;
    printf("%lld ms: no command for %lld ms, wheels stopped\n", (long long)now_ms(), (long long)(now_ms() - last_ms));
  }
}

int main(void) {
  setvbuf(stdout, NULL, _IOLBF, 0);
  rcl_allocator_t memory = rcl_get_default_allocator();
  rclc_support_t support;
  rcl_node_t node = rcl_get_zero_initialized_node();
  rcl_subscription_t sub = rcl_get_zero_initialized_subscription();
  rcl_timer_t timer = rcl_get_zero_initialized_timer();
  rclc_executor_t executor = rclc_executor_get_zero_initialized_executor();
#define OK(x) if ((x) != RCL_RET_OK) { printf("failed: %s\n", #x); return 1; }
  OK(rclc_support_init(&support, 0, NULL, &memory))
  OK(rclc_node_init_default(&node, "wheels", "", &support))
  OK(rclc_subscription_init_best_effort(&sub, &node, ROSIDL_GET_MSG_TYPE_SUPPORT(geometry_msgs, msg, Twist), "cmd_vel"))
  OK(rclc_timer_init_default2(&timer, &support, RCL_MS_TO_NS(20), on_timer, true))
  OK(rclc_executor_init(&executor, &support.context, 2, &memory))        /* 2 = one subscription + one timer */
  OK(rclc_executor_add_subscription(&executor, &sub, &command, &on_command, ON_NEW_DATA))
  OK(rclc_executor_add_timer(&executor, &timer))
  return rclc_executor_spin(&executor) != RCL_RET_OK;
}
