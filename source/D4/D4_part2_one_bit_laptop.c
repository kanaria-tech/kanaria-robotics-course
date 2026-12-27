// The sign reader (576-128-128-3) with 32, 8 and 1 bit on ONE core of a laptop with an ARM processor, and the speed of one long sum.
// clang -O3 -mcpu=native -ffast-math D4_part2_one_bit_laptop.c -o onebit && ./onebit <folder with the *_network.bin> <file with test pictures>
// The test file: 32-bit number n, then n times (one byte answer, 72 bytes picture = 576 bits). D4_part2_numbers.py writes it.
// 40 measurements in mixed order; prints median, best and worst, because other programs run on the laptop.
#include <arm_neon.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#define REP 40
static double now(void) { struct timespec t; clock_gettime(CLOCK_THREAD_CPUTIME_ID, &t); return t.tv_sec + 1e-9 * t.tv_nsec; }
static int cmp(const void *a, const void *b) { double x = *(const double *)a - *(const double *)b; return x < 0 ? -1 : x > 0; }
static const int S[4] = {576, 128, 128, 3};

// ---------- the network in three formats (rows = weights of one neuron)
static float FW[3][128 * 576], FB[3][128], IB[3][128], ST[3];
static int8_t IW[3][128 * 576];
static uint64_t BW[3][128][9]; static uint16_t BT[2][128]; static float BA[3], BC[3];
static uint8_t *PIC; static int NP;

static uint8_t *slurp(const char *d, const char *f) { char p[1000]; snprintf(p, 1000, "%s/%s", d, f); FILE *h = fopen(p, "rb"); if (!h) { perror(p); exit(1); } fseek(h, 0, 2); long n = ftell(h); rewind(h); uint8_t *b = malloc(n); fread(b, 1, n, h); fclose(h); return b; }
static void load(const char *d) {
  uint8_t *f = slurp(d, "float_network.bin"), *i = slurp(d, "int8_network.bin"), *b = slurp(d, "binary_network.bin");
  for (int l = 0; l < 3; l++) {
    int n = S[l], m = S[l + 1];
    memcpy(FW[l], f, 4 * n * m); f += 4 * n * m; memcpy(FB[l], f, 4 * m); f += 4 * m;
    memcpy(&ST[l], i, 4); i += 4; memcpy(IW[l], i, n * m); i += n * m; memcpy(IB[l], i, 4 * m); i += 4 * m;
    for (int k = 0; k < m; k++) { memcpy(BW[l][k], b, n / 8); b += n / 8; if (l < 2) { memcpy(&BT[l][k], b, 2); b += 2; } else { memcpy(&BA[k], b, 4); memcpy(&BC[k], b + 4, 4); b += 8; } }
  }
}
static float fdot(const float *a, const float *b, int n) {
  float32x4_t s[4] = {vdupq_n_f32(0), vdupq_n_f32(0), vdupq_n_f32(0), vdupq_n_f32(0)};
  for (int i = 0; i < n; i += 16) for (int j = 0; j < 4; j++) s[j] = vfmaq_f32(s[j], vld1q_f32(a + i + 4 * j), vld1q_f32(b + i + 4 * j));
  return vaddvq_f32(vaddq_f32(vaddq_f32(s[0], s[1]), vaddq_f32(s[2], s[3])));
}
static int idot(const int8_t *a, const int8_t *b, int n) {
  int32x4_t s[4] = {vdupq_n_s32(0), vdupq_n_s32(0), vdupq_n_s32(0), vdupq_n_s32(0)};
  for (int i = 0; i < n; i += 64) for (int j = 0; j < 4; j++) s[j] = vdotq_s32(s[j], vld1q_s8(a + i + 16 * j), vld1q_s8(b + i + 16 * j));
  return vaddvq_s32(vaddq_s32(vaddq_s32(s[0], s[1]), vaddq_s32(s[2], s[3])));
}
static int bdiff(const uint64_t *a, const uint64_t *b, int words) {           // how many bits are different: XOR and count
  uint16x8_t s = vdupq_n_u16(0); int i = 0;
  for (; i + 2 <= words; i += 2) s = vpadalq_u8(s, vcntq_u8(veorq_u8(vld1q_u8((const uint8_t *)(a + i)), vld1q_u8((const uint8_t *)(b + i)))));
  int r = vaddvq_u16(s); if (i < words) r += __builtin_popcountll(a[i] ^ b[i]);
  return r;
}
static int best(const float *v) { return v[0] >= v[1] ? (v[0] >= v[2] ? 0 : 2) : (v[1] >= v[2] ? 1 : 2); }
static void unpackf(const uint8_t *p, float *x) { for (int i = 0; i < 576; i++) x[i] = p[i >> 3] >> (7 - (i & 7)) & 1 ? 1 : -1; }
static void unpacki(const uint8_t *p, int8_t *x) { for (int i = 0; i < 576; i++) x[i] = p[i >> 3] >> (7 - (i & 7)) & 1 ? 1 : -1; }
static int netf(const uint8_t *p) {
  float x[576], y[128]; unpackf(p, x);
  for (int l = 0; l < 3; l++) { int n = S[l], m = S[l + 1]; for (int k = 0; k < m; k++) { float v = fdot(x, FW[l] + k * n, n) + FB[l][k]; y[k] = l < 2 && v < 0 ? 0 : v; } memcpy(x, y, 4 * m); }
  return best(y);
}
// 8 bits: the values between the layers are rounded to 8 bits too (0..127, step from the largest value of the picture)
static int neti(const uint8_t *p) {
  int8_t x[576]; float y[128], sx = 1; unpacki(p, x);
  for (int l = 0; l < 3; l++) {
    int n = S[l], m = S[l + 1]; float big = 1e-9f;
    for (int k = 0; k < m; k++) { float v = sx * ST[l] * idot(x, IW[l] + k * n, n) + IB[l][k]; y[k] = l < 2 && v < 0 ? 0 : v; if (y[k] > big) big = y[k]; }
    if (l < 2) { sx = big / 127; float q = 127 / big; for (int k = 0; k < m; k++) x[k] = (int8_t)(y[k] * q + 0.5f); }
  }
  return best(y);
}
static int netb(const uint8_t *p) {
  uint64_t x[9]; memcpy(x, p, 72); float y[3];
  for (int l = 0; l < 2; l++) { uint8_t o[16] = {0}; int n = S[l]; for (int k = 0; k < 128; k++) if (n - bdiff(x, BW[l][k], n / 64) >= BT[l][k]) o[k >> 3] |= 128 >> (k & 7); memcpy(x, o, 16); }
  for (int k = 0; k < 3; k++) y[k] = BA[k] * (128 - bdiff(x, BW[2][k], 2)) + BC[k];
  return best(y);
}
// ---------- one long sum, as in D4_part1_number_format_laptop.c
#define N 4096
__attribute__((noinline)) static float f32(const float *a, const float *b) { float32x4_t s[8]; for (int j = 0; j < 8; j++) s[j] = vdupq_n_f32(0); for (int i = 0; i < N; i += 32) for (int j = 0; j < 8; j++) s[j] = vfmaq_f32(s[j], vld1q_f32(a + i + 4 * j), vld1q_f32(b + i + 4 * j)); for (int j = 1; j < 8; j++) s[0] = vaddq_f32(s[0], s[j]); return vaddvq_f32(s[0]); }
__attribute__((noinline)) static float i8(const int8_t *a, const int8_t *b) { int32x4_t s[8]; for (int j = 0; j < 8; j++) s[j] = vdupq_n_s32(0); for (int i = 0; i < N; i += 128) for (int j = 0; j < 8; j++) s[j] = vdotq_s32(s[j], vld1q_s8(a + i + 16 * j), vld1q_s8(b + i + 16 * j)); for (int j = 1; j < 8; j++) s[0] = vaddq_s32(s[0], s[j]); return vaddvq_s32(s[0]); }
__attribute__((noinline)) static float b1(const uint8_t *a, const uint8_t *b) { // 4,096 connections = 512 bytes
  uint16x8_t s[4]; for (int j = 0; j < 4; j++) s[j] = vdupq_n_u16(0);
  for (int i = 0; i < N / 8; i += 64) for (int j = 0; j < 4; j++) s[j] = vpadalq_u8(s[j], vcntq_u8(veorq_u8(vld1q_u8(a + i + 16 * j), vld1q_u8(b + i + 16 * j))));
  return N - 2.0f * (vaddlvq_u16(s[0]) + vaddlvq_u16(s[1]) + vaddlvq_u16(s[2]) + vaddlvq_u16(s[3]));
}
__attribute__((noinline)) static float one(const float *a, const float *b) {
  float s = 0;
#pragma clang loop vectorize(disable) unroll(disable)
  for (int i = 0; i < N; i++) { s += a[i] * b[i]; __asm__ volatile("" : "+w"(s)); }
  return s;
}
static void show(const char *what, double *t, const char *unit) { qsort(t, REP, 8, cmp); printf("%-22s median %8.3f   lowest %8.3f   highest %8.3f %s\n", what, t[REP / 2], t[0], t[REP - 1], unit); }
int main(int c, char **v) {
  load(v[1]); FILE *h = fopen(v[2], "rb"); uint32_t n; fread(&n, 4, 1, h); NP = n; PIC = malloc(73L * n); fread(PIC, 73, n, h); fclose(h);
  int (*net[3])(const uint8_t *) = {netf, neti, netb}; const char *nn[3] = {"network 32 bits", "network 8 bits", "network 1 bit"};
  for (int k = 0; k < 3; k++) { int ok = 0; for (int i = 0; i < NP; i++) ok += net[k](PIC + 73 * i + 1) == PIC[73 * i]; printf("%-22s right %d of %d\n", nn[k], ok, NP); }
  static double T[4][REP]; volatile int sink = 0; int R[3] = {4000, 8000, 60000};
  for (int rep = 0; rep < REP; rep++) for (int k = 0; k < 3; k++) { double t = now(); for (int r = 0; r < R[k]; r++) sink += net[k](PIC + 73 * (r % NP) + 1); T[k][rep] = (now() - t) / R[k] * 1e6; }
  for (int k = 0; k < 3; k++) show(nn[k], T[k], "microseconds per picture");
  static float fa[N], fb[N]; static int8_t ia[N], ib[N]; static uint8_t ba[N / 8], bb[N / 8]; srand(1); int ref = 0;
  for (int i = 0; i < N; i++) { int x = rand() >> 7 & 1, y = rand() >> 7 & 1; fa[i] = ia[i] = 2 * x - 1; fb[i] = ib[i] = 2 * y - 1; ba[i / 8] |= x << i % 8; bb[i / 8] |= y << i % 8; ref += (2 * x - 1) * (2 * y - 1); }
  printf("same answer: %d %.0f %.0f %.0f %.0f\n", ref, one(fa, fb), f32(fa, fb), i8(ia, ib), b1(ba, bb));
  int Q[4] = {2000, 20000, 60000, 300000}; volatile float fs = 0; const char *fn[4] = {"32 bits one by one", "32 bits vector", "8 bits vector", "1 bit, XOR and count"};
  for (int rep = 0; rep < REP; rep++) for (int k = 0; k < 4; k++) { double t = now(); float s = 0; for (int r = 0; r < Q[k]; r++) { __asm__ volatile("" ::: "memory"); s += k == 0 ? one(fa, fb) : k == 1 ? f32(fa, fb) : k == 2 ? i8(ia, ib) : b1(ba, bb); } T[k][rep] = N / ((now() - t) / Q[k]) / 1e9; fs += s; }
  for (int k = 0; k < 4; k++) show(fn[k], T[k], "billion connections per second");
  return 0;
}
