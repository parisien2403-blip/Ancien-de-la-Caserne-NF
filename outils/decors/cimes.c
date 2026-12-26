/* Les montagnes du Corbier (la Maurienne, les Aiguilles d'Arves) : un relief de 21 km de côté, soulevé puis creusé par l'eau comme un vrai, peint d'après l'altitude, la pente, les creux ; vu depuis la station
     gcc -O3 -march=native -fopenmp cimes.c -o cimes -lm ; ./cimes relief sortie/   puis   ./cimes vue sortie/ largeur hauteur
   x, z : les mètres du jeu (z croissant : les pistes, en face des immeubles) ; y = 0 : la promenade, à 1550 m */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#define N 1536
#define C 14.f
static float H[N*N], T[N*N], A[N*N], U[N*N], W[N*N]; static int R[N*N], O[N*N];
#define I(x,z) ((z)*N+(x))
static inline float cl(float a,float b,float x){return x<a?a:x>b?b:x;}
static inline float ss(float a,float b,float x){x=cl(0,1,(x-a)/(b-a));return x*x*(3-2*x);}
static inline float mx(float a,float b,float t){return a+(b-a)*t;}
static inline float h2(int x,int y){uint32_t n=(uint32_t)x*374761393u+(uint32_t)y*668265263u;n=(n^(n>>13))*1274126177u;n^=n>>16;return (n&0xffffff)/16777216.f;}
static inline float vn(float x,float y){int i=floorf(x),j=floorf(y);float u=x-i,v=y-j;u=u*u*u*(u*(u*6-15)+10);v=v*v*v*(v*(v*6-15)+10);return mx(mx(h2(i,j),h2(i+1,j),u),mx(h2(i,j+1),h2(i+1,j+1),u),v);}
static float fb(float x,float y,int o){float s=0,a=.5,n=0;for(int k=0;k<o;k++){s+=a*vn(x,y);n+=a;a*=.5;float t=x*1.62f-y*1.18f+7.3f;y=x*1.18f+y*1.62f+3.1f;x=t;}return s/n;}
static float rg(float x,float y,int o){float s=0,a=.5,n=0,w=1;for(int k=0;k<o;k++){float v=1-fabsf(2*vn(x,y)-1);v*=v;s+=a*v*w;n+=a;w=cl(0,1,v*1.6f);a*=.5;float t=x*1.62f-y*1.18f+7.3f;y=x*1.18f+y*1.62f+3.1f;x=t;}return s/n;}
static float seg(float x,float z,const float*p,int n,float*h){float b=1e9;for(int i=0;i<n-1;i++){float ax=p[i*3],az=p[i*3+1],bx=p[i*3+3],bz=p[i*3+4],dx=bx-ax,dz=bz-az,t=cl(0,1,((x-ax)*dx+(z-az)*dz)/(dx*dx+dz*dz)),d=hypotf(x-ax-dx*t,z-az-dz*t);if(d<b){b=d;*h=mx(p[i*3+2],p[i*3+5],t);}}return b;}
/* les crêtes : x, z, hauteur au-dessus de la station */
static const float K1[]={-9500,1500,1150, -7200,300,1350, -5200,-900,1500, -4600,-1900,1650, -4300,-3200,1500, -3300,-4700,1250, -1200,-5600,1300, 900,-5900,1500, 2600,-5500,1450, 4300,-4300,1380, 5600,-2600,1550, 6300,-900,1500, 7000,900,1200, 9500,2200,1250};
static const float K2[]={-3600,4300,1500, -2200,3900,1750, -600,3500,1600, 900,3300,1700, 2600,3700,1850, 4200,3300,1500, 5600,3900,1500};
static const float V1[]={-12500,-1500,-520, -9000,-900,-555, -3300,-500,-560, -1500,-1500,-600, 500,-1900,-680, 2600,-1700,-760, 3900,-600,-820, 4700,1200,-880, 9500,1500,-1000, 12500,1700,-1150};
static float base(float x,float z){float qx=x+(fb(x/1500,z/1500,4)-.5f)*1500,qz=z+(fb(x/1500+40,z/1500+9,4)-.5f)*1500,h,b=-120;
  float d=seg(qx,qz,K1,14,&h);b=fmaxf(b,h*expf(-powf(d/2300,1.25f))-300*(1-expf(-d/2300)));
  float d2=seg(qx,qz,K2,7,&h);b=fmaxf(b,h*expf(-powf(d2/1500,1.3f))-60);
  float v=seg(qx,qz,V1,10,&h),w=expf(-powf(v/1150,2));b=mx(b,h,w);
  return b;}
static float site(float x,float z){float r=hypotf(x+50,z-20),f;
  if(z>49){float d=z-49;f=2.82f+d*.24f+fmaxf(0,d-120)*.18f;if(d>400)f-=(d-400)*.08f;f+=sinf(-x*.013f+1.2f)*fminf(1,d/60)*14+sinf(-x*.031f+z*.02f)*fminf(1,d/40)*5;}else f=0;
  float s=ss(-40,60,z);float bas=-fmaxf(0,r-230)*.17f;return mx(bas,f,s);}
static void ordre(void){ /* du bas vers le haut, en remplissant les cuvettes */
  static int tas[N*N+8];static uint8_t vu[N*N];int n=0,m=0;memset(vu,0,sizeof vu);
  #define ECH(a,b){int t_=tas[a];tas[a]=tas[b];tas[b]=t_;}
  #define POUSSE(i){int k_=n++;tas[k_]=i;while(k_&&H[tas[(k_-1)/2]]>H[tas[k_]]){ECH(k_,(k_-1)/2);k_=(k_-1)/2;}}
  for(int k=0;k<N;k++){int e[4]={I(k,0),I(k,N-1),I(0,k),I(N-1,k)};for(int q=0;q<4;q++)if(!vu[e[q]]){vu[e[q]]=1;R[e[q]]=e[q];POUSSE(e[q]);}}
  while(n){int i=tas[0];tas[0]=tas[--n];int k=0;for(;;){int a=2*k+1,b=a+1,c=k;if(a<n&&H[tas[a]]<H[tas[c]])c=a;if(b<n&&H[tas[b]]<H[tas[c]])c=b;if(c==k)break;ECH(c,k);k=c;}
    O[m++]=i;int x=i%N,z=i/N;for(int dz=-1;dz<=1;dz++)for(int dx=-1;dx<=1;dx++){if(!dx&&!dz)continue;int X=x+dx,Z=z+dz;if(X<0||Z<0||X>=N||Z>=N)continue;int j=I(X,Z);if(vu[j])continue;vu[j]=1;if(H[j]<=H[i])H[j]=H[i]+.02f;R[j]=i;POUSSE(j);}}
}
static void recepteurs(void){
  #pragma omp parallel for
  for(int z=1;z<N-1;z++)for(int x=1;x<N-1;x++){int i=I(x,z);float b=0;for(int dz=-1;dz<=1;dz++)for(int dx=-1;dx<=1;dx++){if(!dx&&!dz)continue;int j=I(x+dx,z+dz);float s=(H[i]-H[j])/((dx&&dz)?1.41421f:1)*(.86f+.28f*h2(i,j&1023));if(s>b){b=s;R[i]=j;}}}
}
int relief(const char*d){
  #pragma omp parallel for
  for(int z=0;z<N;z++)for(int x=0;x<N;x++){float X=(x-N/2)*C,Z=(z-N/2)*C,b=base(X,Z),k=ss(-300,900,b);T[I(x,z)]=b;H[I(x,z)]=b*.72f+(rg(X/2100,Z/2100,6)-.35f)*(120+420*k);U[I(x,z)]=fmaxf(.15f,(b+700)/1500);}
  for(int it=0;it<46;it++){ordre();recepteurs();for(int i=0;i<N*N;i++)A[i]=1;for(int k=N*N-1;k>=0;k--){int i=O[k];if(R[i]!=i)A[R[i]]+=A[i];}
    float K=.048f;for(int k=0;k<N*N;k++){int i=O[k],r=R[i];if(r==i)continue;float f=K*powf(A[i],.46f),h=H[i]+6.0f*U[i];if(h>H[r])H[i]=(h+f*H[r])/(1+f);
      int dx_=i%N-r%N,dz_=i/N-r/N;float q=520*(vn((i%N)*.023f,(i/N)*.023f)-.5f),tl=mx(.60f,1.55f,ss(330,1150,H[i]+q))*C*((dx_&&dz_)?1.41421f:1);if(H[i]>H[r]+tl)H[i]=H[r]+tl;}
    for(int q=0;q<3;q++){memcpy(W,H,sizeof H);
      #pragma omp parallel for
      for(int z=1;z<N-1;z++)for(int x=1;x<N-1;x++){int i=I(x,z);float s=0,tl=mx(.56f,1.5f,ss(330,1150,W[i]+260*(vn(x*.021f,z*.021f)-.5f)))*C;for(int dz=-1;dz<=1;dz++)for(int dx=-1;dx<=1;dx++){if(!dx&&!dz)continue;float l=(dx&&dz)?1.414f:1,e=W[i]-W[I(x+dx,z+dz)];if(e>tl*l)s-=e-tl*l;else if(-e>tl*l)s+=-e-tl*l;}H[i]+=s*.11f;}}
    if(it%20==0){float a=-1e9,b=1e9;for(int i=0;i<N*N;i++){a=fmaxf(a,H[i]);b=fminf(b,H[i]);}printf("%d  %.0f %.0f\n",it,b,a);fflush(stdout);}}
  /* les trois Aiguilles d'Arves : méridionale, centrale (la plus haute, tête carrée), septentrionale (la tête de chat) */
  {const float P[][6]={{-4980,-1500,2080,150,250,.0f},{-4720,-2010,2130,165,235,.45f},{-4430,-2480,2010,150,215,-.3f},{-4830,-1760,1720,240,300,.2f},{-4560,-2260,1700,240,300,.1f}};
   #pragma omp parallel for
   for(int z=0;z<N;z++)for(int x=0;x<N;x++){float X=(x-N/2)*C,Z=(z-N/2)*C;float*h=&H[I(x,z)];{static const float L_[]={-5250,-900,1330, -4980,-1500,1560, -4720,-2010,1600, -4430,-2480,1520, -4250,-3100,1300};float hh,d=seg(X+(fb(X/500,Z/500,5)-.5f)*420,Z+(fb(X/500+5,Z/500+2,5)-.5f)*420,L_,5,&hh),s_=hh-d*mx(.98f,.50f,ss(250,1300,d))+(190*(fb(X/900,Z/900,3)-.5f)*ss(300,1200,d)+150*(rg(X/420,Z/420,5)-.4f)*ss(0,200,d)*ss(2000,500,d)),e=130,q=cl(0,1,.5f+.5f*(s_-*h)/e);*h=mx(*h,s_,q)+e*q*(1-q);}for(int k=0;k<5;k++){float qx=X+(fb(X/160,Z/160,4)-.5f)*150,qz=Z+(fb(X/160+9,Z/160+4,4)-.5f)*150,dx=qx-P[k][0],dz=qz-P[k][1],c=cosf(P[k][5]),s=sinf(P[k][5]),u=(dx*c+dz*s)/P[k][3],v=(dz*c-dx*s)/P[k][4],r=sqrtf(u*u+v*v),p=P[k][2]-560*powf(r,1.35f)+60*(rg(X/110,Z/110,3)-.4f);if(r<1.75f){float e=60,q=cl(0,1,.5f+.5f*(p-*h)/e);*h=mx(*h,p,q)+e*q*(1-q);}}}}
  #pragma omp parallel for
  for(int z=0;z<N;z++)for(int x=0;x<N;x++){float X=(x-N/2)*C,Z=(z-N/2)*C,r=hypotf(X+50,Z-20);if(Z>60)r=fmaxf(r-120,0);H[I(x,z)]=mx(site(X,Z),H[I(x,z)],ss(260,1250,r));}
  for(int i=0;i<N*N;i++)A[i]=1;ordre();for(int i=0;i<N*N;i++)A[i]=1;for(int k=N*N-1;k>=0;k--){int i=O[k];if(R[i]!=i)A[R[i]]+=A[i];}
  char f[300];sprintf(f,"%s/relief.f32",d);FILE*o=fopen(f,"wb");fwrite(H,4,N*N,o);fwrite(A,4,N*N,o);fclose(o);return 0;}
static float lire(const float*M,float x,float z){x=cl(1,N-3,x/C+N/2);z=cl(1,N-3,z/C+N/2);int i=x,j=z;float u=x-i,v=z-j,r[4];for(int k=0;k<4;k++){const float*p=M+I(i-1,j-1+k);r[k]=p[1]+.5f*u*(p[2]-p[0]+u*(2*p[0]-5*p[1]+4*p[2]-p[3]+u*(3*(p[1]-p[2])+p[3]-p[0])));}return r[1]+.5f*v*(r[2]-r[0]+v*(2*r[0]-5*r[1]+4*r[2]-r[3]+v*(3*(r[1]-r[2])+r[3]-r[0])));}
typedef struct{float h,p,roc,bois,arbre,nx,nz,cr;}Pt;
static Pt point(float x,float z,float px){Pt q;float e=C*.8f,h=lire(H,x,z),gx=(lire(H,x+e,z)-lire(H,x-e,z))/(2*e),gz=(lire(H,x,z+e)-lire(H,x,z-e))/(2*e),p=sqrtf(gx*gx+gz*gz);q.nx=gx;q.nz=gz;q.p=p;float al=1550+h,nz_=fb(x/210,z/210,4)-.5f;
  float e2=C*3,lap=(lire(H,x+e2,z)+lire(H,x-e2,z)+lire(H,x,z+e2)+lire(H,x,z-e2)-4*h)/e2;q.cr=lap;
  q.roc=ss(.78f,1.08f,p+nz_*.55f+ss(2300,3100,al)*.30f-lap*.10f);
  float r=hypotf(x+50,z-20);
  float lim=1980+nz_*420+gx*60-gz*40;q.bois=ss(lim+60,lim-60,al)*ss(-.13f,.06f,fb(x/420+3,z/420+8,4)-.5f+(al<1300?.13f:0)+.10f*ss(.3f,.7f,p))*(1-q.roc)*ss(300,620,r);
  /* le grain du rocher : des arêtes et des couloirs dans le sens de la pente, des strates */
  if(q.roc>.01f){float g=1/(p+.001f),dx=gx*g,dz=gz*g,u=(x*-dz+z*dx),v=(x*dx+z*dz);float a=ss(900,2000,al);h+=q.roc*((rg(x/95,z/95,5)-.4f)*(26+46*a)+(rg(u/38,v/170,3)-.4f)*(11+10*a));h+=q.roc*(fb(x/9,z/9,3)-.5f)*7;}
  else h+=(fb(x/40,z/40,3)-.5f)*3;
  q.arbre=0;if(q.bois>.02f){float cs=7.5f;int i=floorf(x/cs),j=floorf(z/cs);float b=0;for(int dj=-1;dj<=1;dj++)for(int di=-1;di<=1;di++){float a=h2(i+di,j+dj);if(a>q.bois*1.05f)continue;float cx=(i+di+.15f+.7f*h2(i+di+77,j+dj))*cs,cz=(j+dj+.15f+.7f*h2(i+di,j+dj+55))*cs,ht=9+9*h2(i+di+5,j+dj+9),d=hypotf(x-cx,z-cz);float k=ht-d*(ht/3.6f);if(k>b)b=k;}q.arbre=b;h+=b;}
  q.h=h;return q;}
int vue(const char*d,int LW,int LH,float e0,float e1){char f[300];sprintf(f,"%s/relief.f32",d);FILE*i_=fopen(f,"rb");if(!i_||fread(H,4,N*N,i_)!=N*N||fread(A,4,N*N,i_)!=N*N)return 1;fclose(i_);
  uint8_t*Co=calloc(LW*LH,4),*No=calloc(LW*LH,4);const float ox=-50,oy=14,oz=20;
  #pragma omp parallel for schedule(dynamic,16)
  for(int c=0;c<LW;c++){float a=(c+.5f)/LW*6.2831853f,sx=cosf(a),sz=sinf(a),r=150;int row=0;float ph=0,pr=r;Pt q=point(ox+sx*r,oz+sz*r,1);ph=q.h;
    while(r<10400&&row<LH){float st=fmaxf(.5f,r*.00042f);r+=st;q=point(ox+sx*r,oz+sz*r,r);float t0=tanf((e0+(e1-e0)*(row+.5f)/LH)*.01745329f);
      while(row<LH&&q.h-oy>t0*r){/* on touche */float x=ox+sx*r,z=oz+sz*r,al=1550+q.h,e=fmaxf(1.2f,r*.0011f);
        float hx=(point(x+e,z,r).h-point(x-e,z,r).h)/(2*e),hz=(point(x,z+e,r).h-point(x,z-e,r).h)/(2*e);float p=sqrtf(hx*hx+hz*hz),n1=fb(x/60,z/60,4),n2=fb(x/14+5,z/14,3),n3=fb(x/520,z/520,3);
        float k=1/sqrtf(1+hx*hx+hz*hz),nx=-hx*k,nz=-hz*k;
        /* l'ombre des creux : le ciel caché par le relief autour, à trois échelles */
        float ao=0;{float h0=lire(H,x,z);for(int s=0;s<3;s++){float R_=60*powf(3.4f,s),b=0;for(int w=0;w<6;w++){float t=w*1.0472f+s;float s_=(lire(H,x+cosf(t)*R_,z+sinf(t)*R_)-h0)/R_;b+=s_>0?atanf(s_):0;}ao+=b/6;}ao=expf(-ao*.95f);}
        /* les couleurs */
        float pre[3]={mx(.20f,.33f,n1),mx(.29f,.37f,n1),mx(.095f,.14f,n2)},sec=ss(2050,2650,al+(n3-.5f)*500);pre[0]=mx(pre[0],.40f+.08f*n1,sec);pre[1]=mx(pre[1],.345f+.05f*n1,sec);pre[2]=mx(pre[2],.19f,sec);
        float rc=mx(.34f,.50f,n1)*(.80f+.4f*n2),st_=.86f+.14f*sinf(q.h*.16f+8*fb(x/300,z/300,2))*ss(.3f,.7f,n3+.1f);float ro[3]={rc*1.02f*st_,rc*.95f*st_,rc*.86f*st_};float oc=ss(.55f,.8f,fb(x/170+31,z/170,4));ro[0]*=mx(1,1.10f,oc);ro[2]*=mx(1,.74f,oc);
        float eb=ss(.45f,.72f,p)*ss(2050,2500,al+n1*300)*ss(-.05f,.25f,q.cr+.12f)*(1-q.roc);float eg=.42f+.10f*n2;
        float cc[3];for(int w=0;w<3;w++){cc[w]=mx(pre[w],eg*(w==0?1.02f:w==1?.97f:.88f),eb);cc[w]=mx(cc[w],ro[w],q.roc);}
        if(q.arbre>.4f){float t=h2(floorf(x/7.5f),floorf(z/7.5f)),mel=ss(1750,2050,al)*(t>.55f);float v=.55f+.45f*cl(0,1,q.arbre/13);cc[0]=mx(.045f,.15f,mel)*v*(.8f+.5f*t);cc[1]=mx(.092f,.19f,mel)*v*(.8f+.4f*t);cc[2]=mx(.050f,.065f,mel)*v;}else if(q.bois>.2f)for(int w=0;w<3;w++)cc[w]*=1-.45f*q.bois;
        /* les névés, dans les creux à l'ombre, tout en haut */
        float ne=ss(2850,3150,al+(n1-.5f)*300+q.cr*420-hz*90)*ss(1.25f,.75f,p)*ss(-.02f,.16f,q.cr+.02f);for(int w=0;w<3;w++)cc[w]=mx(cc[w],w==2?.95f:.90f,ne);
        float li=sqrtf(cl(0,1,(logf(r)-logf(150.f))/(logf(10400.f)-logf(150.f))));
        int o=((LH-1-row)*LW+c)*4;for(int w=0;w<3;w++)Co[o+w]=255*powf(cl(0,1,cc[w]),1/2.2f)+.5f;Co[o+3]=255;No[o]=127.5f+127*nx;No[o+1]=127.5f+127*nz;No[o+2]=255*ao;No[o+3]=255*li;
        row++;t0=tanf((e0+(e1-e0)*(row+.5f)/LH)*.01745329f);}
    }
    for(;row<LH&&row>0;row++){int o=((LH-1-row)*LW+c)*4;memcpy(Co+o,Co+o+LW*4,3);memcpy(No+o,No+o+LW*4,3);}}
  sprintf(f,"%s/couleur.rgba",d);FILE*o=fopen(f,"wb");fwrite(Co,4,LW*LH,o);fclose(o);sprintf(f,"%s/normale.rgba",d);o=fopen(f,"wb");fwrite(No,4,LW*LH,o);fclose(o);return 0;}
int maille(const char*d,int NA,int NR){char f[300];sprintf(f,"%s/relief.f32",d);FILE*i=fopen(f,"rb");if(!i||fread(H,4,N*N,i)!=N*N)return 1;fclose(i);sprintf(f,"%s/maille.i16",d);FILE*o=fopen(f,"wb");for(int j=0;j<NR;j++)for(int k=0;k<NA;k++){float r=150*powf(10400.f/150,(float)j/(NR-1)),a=k*6.2831853f/NA;Pt q=point(-50+cosf(a)*r,20+sinf(a)*r,r);int16_t v=cl(-32000,32000,(q.h-q.arbre*.4f)*12);fwrite(&v,2,1,o);}fclose(o);return 0;}
int main(int n,char**v){if(!strcmp(v[1],"relief"))return relief(v[2]);if(!strcmp(v[1],"maille"))return maille(v[2],atoi(v[3]),atoi(v[4]));return vue(v[2],atoi(v[3]),atoi(v[4]),atof(v[5]),atof(v[6]));}
