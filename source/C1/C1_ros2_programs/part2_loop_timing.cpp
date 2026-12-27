// How late does a loop wake up? Lecture C1, part 2. Works on macOS and Linux.
//   c++ -O2 -std=c++17 part2_loop_timing.cpp -o loop && ./loop 100 60 normal
// arguments: rounds per second, seconds, "normal" or "priority" (asks the system for real-time treatment of this thread)
// prints one line of JSON: the lateness of every round against its appointment, in microseconds, as numbers of a distribution
#include <algorithm>
#include <chrono>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <thread>
#include <vector>
#ifdef __APPLE__
#include <mach/mach.h>
#include <mach/mach_time.h>
#include <mach/thread_policy.h>
#include <pthread.h>
#else
#include <pthread.h>
#include <sched.h>
#endif

static bool ask_for_priority(double period_s) {
#ifdef __APPLE__
  mach_timebase_info_data_t tb;
  mach_timebase_info(&tb);
  auto ticks = [&](double s) { return static_cast<uint32_t>(s * 1e9 * tb.denom / tb.numer); };
  thread_time_constraint_policy_data_t p{ticks(period_s), ticks(0.0002), ticks(0.0005), 1};
  return thread_policy_set(mach_thread_self(), THREAD_TIME_CONSTRAINT_POLICY, reinterpret_cast<thread_policy_t>(&p),
                           THREAD_TIME_CONSTRAINT_POLICY_COUNT) == KERN_SUCCESS;
#else
  sched_param p{};
  p.sched_priority = 50;                                   // the value that ros2_control asks for
  return pthread_setschedparam(pthread_self(), SCHED_FIFO, &p) == 0;
#endif
}

int main(int argc, char **argv) {
  using clock = std::chrono::steady_clock;
  const double rate = argc > 1 ? atof(argv[1]) : 100, seconds = argc > 2 ? atof(argv[2]) : 10;
  const bool priority = argc > 3 && !strcmp(argv[3], "priority");
  const bool granted = priority && ask_for_priority(1 / rate);
  const auto period = std::chrono::nanoseconds(static_cast<long long>(1e9 / rate));
  std::vector<double> late;
  late.reserve(static_cast<size_t>(rate * seconds) + 10);
  auto next = clock::now() + period;
  for (long i = 0; i < static_cast<long>(rate * seconds); i++) {
    std::this_thread::sleep_until(next);                   // the next appointment, not "sleep for 10 ms" (topic D4.4)
    late.push_back(std::chrono::duration<double, std::micro>(clock::now() - next).count());
    next += period;
  }
  std::vector<double> s = late;
  std::sort(s.begin(), s.end());
  auto q = [&](double p) { return s[static_cast<size_t>(p * (s.size() - 1))]; };
  printf("{\"rate\": %g, \"rounds\": %zu, \"priority_asked\": %s, \"priority_granted\": %s, \"median_us\": %.1f, \"p99_us\": %.1f, "
         "\"p999_us\": %.1f, \"worst_us\": %.1f, \"rounds_later_than_one_period\": %ld, \"worst_of_the_first_n_rounds_us\": {",
         rate, s.size(), priority ? "true" : "false", granted ? "true" : "false", q(.5), q(.99), q(.999), s.back(),
         static_cast<long>(std::count_if(s.begin(), s.end(), [&](double x) { return x > 1e6 / rate; })));
  for (size_t n = 100; n <= late.size(); n *= 10)
    printf("\"%zu\": %.1f%s", n, *std::max_element(late.begin(), late.begin() + static_cast<long>(n)), n * 10 <= late.size() ? ", " : "");
  printf("}, \"histogram_us\": {");
  const double edge[] = {0, 20, 50, 100, 200, 500, 1000, 2000, 5000, 10000, 20000, 50000, 1e9};
  for (int i = 0; i < 12; i++)
    printf("%s\"%g\": %ld", i ? ", " : "", edge[i], static_cast<long>(std::count_if(s.begin(), s.end(), [&](double x) { return x >= edge[i] && x < edge[i + 1]; })));
  printf("}}\n");
}
