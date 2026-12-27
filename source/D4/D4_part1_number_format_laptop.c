// Speed of one long dot product in several number formats on ONE core of a laptop with an ARM processor (NEON instructions, i8 dot product).
// The first benchmark (D4_part1_number_format_benchmark.c, Intel server with AVX-512) stays as it was.
// clang -O3 -mcpu=native -ffast-math D4_part1_number_format_laptop.c -o bench && ./bench
// 40 measurements per format; prints median, best and worst, because other programs run on the laptop.
#include <arm_neon.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#define N 4096
#define REP 40
static double now(void) { struct timespec t; clock_gettime(CLOCK_THREAD_CPUTIME_ID, &t); return t.tv_sec + 1e-9 * t.tv_nsec; }
static int cmp(const void *a, const void *b) { double x = *(const double *)a - *(const double *)b; return x < 0 ? -1 : x > 0; }

__attribute__((noinline)) static float f32(const float *a, const float *b) {
  float32x4_t s[8]; for (int j = 0; j < 8; j++) s[j] = vdupq_n_f32(0);
  for (int i = 0; i < N; i += 32) for (int j = 0; j < 8; j++) s[j] = vfmaq_f32(s[j], vld1q_f32(a + i + 4 * j), vld1q_f32(b + i + 4 * j));
  for (int j = 1; j < 8; j++) s[0] = vaddq_f32(s[0], s[j]);
  return vaddvq_f32(s[0]);
}
__attribute__((noinline)) static float f16(const float16_t *a, const float16_t *b) {
  float16x8_t s[8]; for (int j = 0; j < 8; j++) s[j] = vdupq_n_f16(0);
  for (int i = 0; i < N; i += 64) for (int j = 0; j < 8; j++) s[j] = vfmaq_f16(s[j], vld1q_f16(a + i + 8 * j), vld1q_f16(b + i + 8 * j));
  float r = 0; for (int j = 0; j < 8; j++) r += vaddvq_f32(vcvt_f32_f16(vget_low_f16(s[j]))) + vaddvq_f32(vcvt_high_f32_f16(s[j]));
  return r;
}
__attribute__((noinline)) static int i8(const int8_t *a, const int8_t *b) {
  int32x4_t s[8]; for (int j = 0; j < 8; j++) s[j] = vdupq_n_s32(0);
  for (int i = 0; i < N; i += 128) for (int j = 0; j < 8; j++) s[j] = vdotq_s32(s[j], vld1q_s8(a + i + 16 * j), vld1q_s8(b + i + 16 * j));
  for (int j = 1; j < 8; j++) s[0] = vaddq_s32(s[0], s[j]);
  return vaddvq_s32(s[0]);
}
__attribute__((noinline)) static float one(const float *a, const float *b) {
  float s = 0;
#pragma clang loop vectorize(disable) unroll(disable)
  for (int i = 0; i < N; i++) { s += a[i] * b[i]; __asm__ volatile("" : "+w"(s)); }
  return s;
}
int main(void) {
  static float fa[N], fb[N]; static float16_t ha[N], hb[N]; static int8_t ia[N], ib[N];
  srand(1); long ref = 0;
  for (int i = 0; i < N; i++) { int x = rand() % 255 - 127, y = rand() % 255 - 127; fa[i] = x; fb[i] = y; ha[i] = x / 128.0f; hb[i] = y / 128.0f; ia[i] = x; ib[i] = y; ref += x * y; }
  printf("same answer: loop %ld, float32 %.0f, int8 %d, float16 %.1f (x 16384 = %.0f)\n", ref, f32(fa, fb), i8(ia, ib), f16(ha, hb), f16(ha, hb) * 16384);
  const char *n[4] = {"float32 one by one", "float32 vector", "float16 vector", "int8 vector"};
  int R[4] = {2000, 20000, 20000, 60000}; static double T[4][REP]; volatile double sink = 0;
  for (int rep = 0; rep < REP; rep++) for (int k = 0; k < 4; k++) {
    double t = now(), s = 0;
    for (int r = 0; r < R[k]; r++) { __asm__ volatile("" ::: "memory"); s += k == 0 ? one(fa, fb) : k == 1 ? f32(fa, fb) : k == 2 ? f16(ha, hb) : i8(ia, ib); }
    T[k][rep] = N / ((now() - t) / R[k]) / 1e9; sink += s;
  }
  for (int k = 0; k < 4; k++) { qsort(T[k], REP, 8, cmp); printf("%-20s median %6.1f   best %6.1f   worst %6.1f billion multiply-and-add per second\n", n[k], T[k][REP / 2], T[k][REP - 1], T[k][0]); }
  return 0;
}
