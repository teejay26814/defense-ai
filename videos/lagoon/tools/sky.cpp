// Ray-marched sunset clouds over the lagoon, written out as one HDR sky picture (.pfm, linear colour).
// g++ -O3 -march=native -ffast-math -fopenmp sky.cpp -o sky && ./sky out.pfm 4096 1024
// The picture covers the upper half of the sky: x = direction all round (sun in the middle), y = height above the horizon.
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
using namespace std;
struct V { float x, y, z; };
static V operator+(V a, V b) { return {a.x+b.x, a.y+b.y, a.z+b.z}; }
static V operator*(V a, float s) { return {a.x*s, a.y*s, a.z*s}; }
static V operator*(V a, V b) { return {a.x*b.x, a.y*b.y, a.z*b.z}; }
static float dot(V a, V b) { return a.x*b.x + a.y*b.y + a.z*b.z; }
static V norm(V a) { return a * (1/sqrtf(dot(a, a))); }
static V mix(V a, V b, float t) { return a*(1-t) + b*t; }
static float clampf(float x, float a = 0, float b = 1) { return min(b, max(a, x)); }
static float smooth(float a, float b, float x) { x = clampf((x-a)/(b-a)); return x*x*(3-2*x); }
static float hashi(int x, int y, int z) { unsigned h = x*374761393u + y*668265263u + z*2147483647u*3u + 1274126177u; h = (h^(h>>13))*1274126177u; h ^= h>>16; h *= 2246822519u; h ^= h>>13; return (h & 0xffffff) / 16777215.f; }
static float noise(V p) {
  int X = floorf(p.x), Y = floorf(p.y), Z = floorf(p.z); float x = p.x-X, y = p.y-Y, z = p.z-Z;
  x = x*x*x*(x*(x*6-15)+10); y = y*y*y*(y*(y*6-15)+10); z = z*z*z*(z*(z*6-15)+10);
  auto L = [](float a, float b, float t) { return a + (b-a)*t; };
  return L(L(L(hashi(X,Y,Z),hashi(X+1,Y,Z),x), L(hashi(X,Y+1,Z),hashi(X+1,Y+1,Z),x), y), L(L(hashi(X,Y,Z+1),hashi(X+1,Y,Z+1),x), L(hashi(X,Y+1,Z+1),hashi(X+1,Y+1,Z+1),x), y), z);
}
static float fbm(V p, int n) { float a = .5, s = 0; for (int i = 0; i < n; i++) { s += a*noise(p); p = V{p.x*2.03f+p.y*.31f+7.1f, p.y*2.03f-p.x*.31f+3.7f, p.z*2.07f+1.9f}; a *= .5; } return s; }
const float R = 6371, B0 = 2.2, B1 = 4.4;                       // km: earth, cloud base and top
static float dens(V p, int n) {                                 // p in km, z = height
  float h = (p.z-B0)/(B1-B0); if (h <= 0 || h >= 1) return 0;
  V q{p.x*.20f+3.1f, p.y*.15f+1.7f, p.z*.42f}; float big = fbm(V{q.x*.55f+4.2f, q.y*.55f+9.3f, .5f}, 3);
  V w{fbm(q*1.7f, 2)*1.1f, fbm(q*1.7f + V{5.2f,1.3f,8.1f}, 2)*1.1f, 0}; float d = fbm(q*2.3f + w, n);
  float cover = .630f - .40f*(big-.32f)*2.0f + .20f*h*h; return clampf((d-cover)*5.5f) * smooth(0, .10f, h) * smooth(1, .55f, h);
}
static float hg(float c, float g) { return (1-g*g) / (4*M_PI*powf(1+g*g-2*g*c, 1.5f)); }
int main(int c, char** v) {
  int W = atoi(v[2]), H = atoi(v[3]); vector<V> img(W*H); V sun = norm({.10f, 1, .022f});
  #pragma omp parallel for schedule(dynamic, 2)
  for (int j = 0; j < H; j++) for (int i = 0; i < W; i++) {
    float az = ((i+.5f)/W*2-1)*M_PI, el = powf((j+.5f)/H, 1.6f)*M_PI/2;   // more rows near the horizon
    V d{sinf(az)*cosf(el), cosf(az)*cosf(el), sinf(el)}; float cs = dot(d, sun), e = d.z, toward = .5f+.5f*cs;
    // clear air
    V top{.016f,.032f,.095f}, midc{.085f,.075f,.175f}, low = mix(V{.12f,.085f,.17f}, V{1.05f,.30f,.085f}, powf(toward, 2.2f)), glow{2.6f,1.05f,.30f};
    V sky = mix(low, midc, smooth(0, .23f, e)); sky = mix(sky, top, smooth(.12f, .75f, e));
    sky = sky + glow*(powf(max(cs, 0.f), 60)*.75f + powf(max(cs, 0.f), 9)*.22f) + V{30,14,4.5f}*smooth(.99988f, .99995f, cs);
    // march the cloud layer
    float r0 = R+B0, r1 = R+B1, b = R*e; float t0 = -b + sqrtf(b*b + r0*r0-R*R), t1 = -b + sqrtf(b*b + r1*r1-R*R); t1 = min(t1, t0+46);
    int n = 110; float dt = (t1-t0)/n, t = t0 + dt*hashi(i, j, 5), T = 1; V acc{0,0,0};
    float ph = .60f*hg(cs, .72f) + .40f*hg(cs, -.10f) + .035f;
    for (int k = 0; k < n && T > .015f; k++, t += dt) {
      V p = d*t; float alt = sqrtf(p.x*p.x + p.y*p.y + (p.z+R)*(p.z+R)) - R; p.z = alt; float D = dens(p, 6); if (D < .004f) continue;
      float od = 0, st = .10f, s = 0; for (int m = 0; m < 6; m++) { s += st; V q = p + sun*s; od += dens(q, 4)*st; st *= 1.75f; }
      float hgt = clampf((alt-B0)/(B1-B0)); float beer = expf(-od*3.6f) + .16f*expf(-od*.55f); float powder = 1-.65f*expf(-D*7);
      V sc = mix(V{7.5f,1.75f,.50f}, V{6.6f,2.3f,1.05f}, hgt);            // light that already crossed the horizon
      V amb = mix(V{.040f,.034f,.072f}, V{.075f,.080f,.165f}, hgt);
      V L = sc*(beer*powder*ph*2.1f) + amb; float far = expf(-t*.012f); L = mix(mix(sky, low, .35f), L, far);
      float a = 1-expf(-D*dt*4.2f); acc = acc + L*(T*a); T *= 1-a;
    }
    float hz = smooth(.085f, .012f, e); V out = acc + sky*T; out = mix(out, low*1.02f + glow*(powf(max(cs, 0.f), 30)*.35f), hz*.75f);
    img[j*W+i] = out;
  }
  FILE* f = fopen(v[1], "wb"); fprintf(f, "PF\n%d %d\n-1.0\n", W, H); fwrite(img.data(), sizeof(V), W*H, f); fclose(f);
}
