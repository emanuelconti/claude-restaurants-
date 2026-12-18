/* ---------- hero: the Earth (WebGL). The poster in the page is this same frame at t = 0 ----------
   sxEarth(box, opt)      returns the globe, or null without WebGL.
   sxEarth(box, opt, cb)  calls cb(globe or null) once the shader is ready, compiling it off the main thread
                          where the browser can (KHR_parallel_shader_compile), so the page never freezes for it.
   opt.px(w) -> canvas size in device px for a globe w css px wide; opt.dot(px) -> scale of the Barcelona dot.
   The posters and the live globe use the same values (sxEarthDot), so frame t = 0 is the poster, pixel for pixel. */
window.sxEarthDot={860:2,1400:1.6};
window.sxEarth=function(box,opt,cb){
  opt=opt||{};
  var cv=box.querySelector('canvas'); if(!cv) return cb?cb(null):null;
  var gl=null; try{ gl=cv.getContext('webgl',{alpha:true,premultipliedAlpha:true,antialias:false,depth:false,stencil:false,preserveDrawingBuffer:!!opt.still,powerPreference:'high-performance'}); }catch(e){}
  if(!gl) return cb?cb(null):null;
  var deriv=gl.getExtension('OES_standard_derivatives');
  var aniso=gl.getExtension('EXT_texture_filter_anisotropic')||gl.getExtension('WEBKIT_EXT_texture_filter_anisotropic');
  /* read once, now: a getParameter after an upload would make the page wait for the GPU */
  var anisoN=aniso?Math.min(8,gl.getParameter(aniso.MAX_TEXTURE_MAX_ANISOTROPY_EXT)||1):1;
  var VS='attribute vec2 p;varying vec2 v;void main(){v=p;gl_Position=vec4(p,0.,1.);}';
  var FS=(deriv?'#extension GL_OES_standard_derivatives : enable\n#define SX_D 1\n':'')+[
  '#ifdef GL_FRAGMENT_PRECISION_HIGH',
  'precision highp float;',
  '#else',
  'precision mediump float;',
  '#endif',
  'varying vec2 v;',
  'uniform sampler2D uDay,uNight,uCloud;',
  'uniform float uLon,uCloudLon,uCloudOn,uRpx,uDpr,uPulse;',
  'uniform vec3 uSun,uMark;',
  'const float RAD=.84,PI=3.14159265,VLAT=.38,ROLL=.17;',
  'vec3 toEarth(vec3 n){float cr=cos(ROLL),sr=sin(ROLL);n=vec3(cr*n.x-sr*n.y,sr*n.x+cr*n.y,n.z);',
  ' float cl=cos(VLAT),sl=sin(VLAT);n=vec3(n.x,n.y*cl+n.z*sl,-n.y*sl+n.z*cl);',
  ' float co=cos(uLon),so=sin(uLon);return vec3(n.x*co+n.z*so,n.y,-n.x*so+n.z*co);}',
  'float uOf(float x){float u1=fract(x);',
  '#ifdef SX_D',
  ' float u2=fract(x+.5)-.5;return fwidth(u1)<=fwidth(u2)+1e-4?u1:u2;',
  '#else',
  ' return u1;',
  '#endif',
  '}',
  'void main(){',
  ' vec2 q=v/RAD; float r=length(q); float px=1./uRpx;',
  ' float a=1.-smoothstep(1.-px*1.2,1.+px*.6,r);',
  ' vec3 surf;',
  ' {',
  '  vec2 qq=r>1.?q/r:q;',
  '  vec3 n=vec3(qq,sqrt(max(0.,1.-dot(qq,qq))));',
  '  vec3 m=toEarth(n);',
  '  float lon=atan(m.x,m.z), lat=asin(clamp(m.y,-1.,1.));',
  '  float x=lon/(2.*PI)+.5, vv=.5-lat/PI;',
  '  vec2 uv=vec2(uOf(x),vv);',
  '  vec3 dc=texture2D(uDay,uv).rgb;',
  '  float ocean=clamp((dc.b-max(dc.r,dc.g*.92))*6.,0.,1.);',
  '  vec3 day=pow(dc,vec3(2.2));',
  '  float ndl=dot(n,uSun);',
  '  float lit=smoothstep(-.12,.2,ndl);',
  '  float diff=max(ndl,0.);',
  '  float cl=texture2D(uCloud,vec2(uOf(x+uCloudLon),vv)).r;',
  '  cl=smoothstep(.12,.95,cl)*uCloudOn;',
  '  vec3 col=day*(.035+1.28*diff);',
  '  vec3 H=normalize(uSun+vec3(0.,0.,1.)); float nh=max(dot(n,H),0.);',
  '  float spec=(pow(nh,420.)*1.05+pow(nh,90.)*.07+pow(nh,18.)*.014)*ocean*(1.-cl);',
  '  col+=vec3(1.,.92,.8)*spec*lit;',
  '  col*=1.-cl*.42;',
  '  col=mix(col,vec3(.96,.97,1.)*(.025+1.18*diff),cl*.9);',
  '  vec3 nl=pow(texture2D(uNight,uv).rgb,vec3(2.2))*vec3(1.7,1.22,.78);',
  '  col+=nl*(1.-lit)*(1.-cl*.75)*2.6;',
  '  float fres=pow(1.-n.z,3.1);',
  '  float sunA=smoothstep(-.4,.5,ndl);',
  '  vec3 sky=vec3(.26,.5,1.);',
  '  col=col*(1.-fres*.5*sunA)+sky*fres*.85*sunA;',
  '  col+=vec3(1.,.42,.16)*.09*fres*exp(-abs(ndl)*9.);',
  '  col+=sky*.006*sunA;',
  '  float d=acos(clamp(dot(m,uMark),-1.,1.))*uRpx/uDpr;',
  '  float vis=smoothstep(.0,.25,n.z);',
  '  float dotA=(1.-smoothstep(2.6,3.6,d))*vis;',
  '  float rr=4.+20.*uPulse;',
  '  float ringA=(1.-smoothstep(.0,1.3,abs(d-rr)))*(1.-uPulse)*.9*vis;',
  '  vec3 sig=vec3(.95,.2,.1);',
  '  col=mix(col,sig*1.4,ringA*.85);',
  '  col=mix(col,vec3(1.,.55,.45)*1.6,dotA);',
  '  col=1.-exp(-col*1.32);',
  '  surf=pow(col,vec3(1./2.2));',
  ' }',
  ' float h=max(r-1.,0.);',
  ' vec2 dir=r>0.?q/r:vec2(0.);',
  ' float sunH=smoothstep(-.6,.7,dot(vec3(dir,0.),uSun)+.1);',
  ' float win=1.-smoothstep(.05,.172,h);',
  ' float g=(exp(-h*17.)*.62+exp(-h*6.)*.13)*(.18+.92*sunH)*win;',
  ' vec3 halo=vec3(.3,.56,1.)*g;',
  ' float ha=clamp(g*.9,0.,1.);',
  ' vec4 o=vec4(surf*a+halo*(1.-a),a+ha*(1.-a));',
  ' float dn=fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453)-.5;',
  ' o.rgb+=vec3(dn)*(1.5/255.)*step(.004,o.a)*(1.-a*.85);',
  ' gl_FragColor=clamp(o,0.,1.);',
  '}'].join('\n');
  /* no status query until the link is done: asking earlier would wait for the compiler */
  function sh(t,s){ var o=gl.createShader(t); gl.shaderSource(o,s); gl.compileShader(o); return o; }
  var vs=sh(gl.VERTEX_SHADER,VS), fs=sh(gl.FRAGMENT_SHADER,FS);
  var pr=gl.createProgram(); gl.attachShader(pr,vs); gl.attachShader(pr,fs); gl.linkProgram(pr);
  var par=cb&&gl.getExtension('KHR_parallel_shader_compile');
  if(!cb) return finish();
  (function poll(){ if(gl.isContextLost()) return cb(null); if(!par||gl.getProgramParameter(pr,par.COMPLETION_STATUS_KHR)) cb(finish()); else setTimeout(poll,24); })();
  return;
  function finish(){
  if(!gl.getProgramParameter(pr,gl.LINK_STATUS)){ if(window.console) console.warn('Sowld earth shader:',gl.getShaderInfoLog(fs)||gl.getShaderInfoLog(vs)||gl.getProgramInfoLog(pr)); return null; }
  gl.useProgram(pr);
  var buf=gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER,buf); gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,-1,1,1,-1,1,1]),gl.STATIC_DRAW);
  var loc=gl.getAttribLocation(pr,'p'); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc,2,gl.FLOAT,false,0,0);
  var U={}; ['uDay','uNight','uCloud','uLon','uCloudLon','uCloudOn','uRpx','uDpr','uPulse','uSun','uMark'].forEach(function(k){ U[k]=gl.getUniformLocation(pr,k); });
  gl.uniform1i(U.uDay,0); gl.uniform1i(U.uNight,1); gl.uniform1i(U.uCloud,2);
  var sun=[-.8,.3,.52], sl=Math.sqrt(sun[0]*sun[0]+sun[1]*sun[1]+sun[2]*sun[2]); sun=sun.map(function(x){return x/sl;});
  gl.uniform3f(U.uSun,sun[0],sun[1],sun[2]);
  /* Barcelona, where Sowld is based */
  var LAT=41.39*Math.PI/180, LON=2.17*Math.PI/180;
  var MK=[Math.cos(LAT)*Math.sin(LON),Math.sin(LAT),Math.cos(LAT)*Math.cos(LON)];
  gl.uniform3f(U.uMark,MK[0],MK[1],MK[2]);
  var LON0=0.36, SPIN=2*Math.PI/260, DRIFT=2*Math.PI/2600, PULSE=2.6;
  function tex(unit,img){ var t=gl.createTexture(); gl.activeTexture(gl.TEXTURE0+unit); gl.bindTexture(gl.TEXTURE_2D,t);
    gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,false); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,false);
    gl.texImage2D(gl.TEXTURE_2D,0,gl.RGB,gl.RGB,gl.UNSIGNED_BYTE,img);
    gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.REPEAT); gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);
    if(deriv){ gl.generateMipmap(gl.TEXTURE_2D); gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR); } else gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);
    gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);
    if(aniso) gl.texParameterf(gl.TEXTURE_2D,aniso.TEXTURE_MAX_ANISOTROPY_EXT,anisoN);
    return t; }
  var dpr=Math.min(opt.dpr||devicePixelRatio||1,opt.maxDpr||2), size=0, bw=box.clientWidth;
  if(window.ResizeObserver) new ResizeObserver(function(e){ bw=e[0].contentRect.width; }).observe(box);
  function fit(){ var w=opt.size||bw||box.clientWidth||1; var px=opt.px?opt.px(w):Math.round(w*dpr); if(px!==size){ size=px; cv.width=px; cv.height=px; gl.viewport(0,0,px,px); gl.uniform1f(U.uRpx,px*.5*.84); gl.uniform1f(U.uDpr,opt.dot?opt.dot(px):dpr); } return w; }
  function draw(t){ fit(); var lon=LON0-SPIN*t; gl.uniform1f(U.uLon,lon); gl.uniform1f(U.uCloudLon,-DRIFT*t); gl.uniform1f(U.uPulse,(t%PULSE)/PULSE);
    gl.clearColor(0,0,0,0); gl.clear(gl.COLOR_BUFFER_BIT); gl.drawArrays(gl.TRIANGLES,0,6); return lon; }
  /* where Barcelona is on screen, for the label */
  function mark(lon){ var co=Math.cos(lon),so=Math.sin(lon), m=MK;
    var x=m[0]*co-m[2]*so, y=m[1], z=m[0]*so+m[2]*co;
    var cl=Math.cos(.38),sl=Math.sin(.38), y2=y*cl-z*sl, z2=y*sl+z*cl;
    var cr=Math.cos(.17),sr=Math.sin(.17), x3=cr*x+sr*y2, y3=-sr*x+cr*y2;
    return {x:.5+x3*.42, y:.5-y3*.42, z:z2}; }
  return { gl:gl, cv:cv, tex:tex, draw:draw, mark:mark, cloudOn:function(k){ gl.uniform1f(U.uCloudOn,k); }, big:function(){ var m=gl.getParameter(gl.MAX_TEXTURE_SIZE)||0; return m>=4096; } };
  }
};
