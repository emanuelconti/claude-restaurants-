/* ---------- hero: the Earth (WebGL). The poster in the page is this same frame at t = 0 ----------
   Two passes: the planet (one ray-traced sphere), then the cities, points of light set on it (sxCities).
   sxEarth(box, opt)      returns the globe, or null without WebGL.
   sxEarth(box, opt, cb)  calls cb(globe or null) once the shader is ready, compiling it off the main thread
                          where the browser can (KHR_parallel_shader_compile), so the page never freezes for it.
   opt.px(w) -> canvas size in device px for a globe w css px wide; opt.dot(px) -> scale of the dots.
   The posters and the live globe use the same values (sxEarthDot), so frame t = 0 is the poster, pixel for pixel. */
window.sxEarthDot={860:2,1400:2};
/* longitude, latitude. One light each, all alike: none is the centre of the others (22 December 2026) */
window.sxCities=[[-2.24,53.48],[-.13,51.51],[2.17,41.39],[-122.42,37.77]]; /* Manchester, London, Barcelona, San Francisco */
/* the longitude, in radians, facing us when the page opens: the Atlantic, the one view with all four cities in it, San
   Francisco on the left and the three European ones on the right. A new value needs new posters. */
window.sxHome=-0.62;
/* where a place is on screen, for its name: x and y as a share of the globe's box, z towards us (1 facing, 0 on the edge) */
window.sxSpot=function(c,lon){ var o=c[0]*Math.PI/180-lon, l=c[1]*Math.PI/180;
  var x=Math.cos(l)*Math.sin(o), y=Math.sin(l), z=Math.cos(l)*Math.cos(o);
  var cl=Math.cos(.38),sl=Math.sin(.38), y2=y*cl-z*sl, z2=y*sl+z*cl, cr=Math.cos(.17),sr=Math.sin(.17);
  return {x:.5+(cr*x+sr*y2)*.42, y:.5-(cr*y2-sr*x)*.42, z:z2}; };
window.sxEarth=function(box,opt,cb){
  opt=opt||{};
  var cv=box.querySelector('canvas'); if(!cv) return cb?cb(null):null;
  var gl=null; try{ gl=cv.getContext('webgl',{alpha:true,premultipliedAlpha:true,antialias:false,depth:false,stencil:false,preserveDrawingBuffer:!!opt.still,powerPreference:'default'}); }catch(e){}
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
  'uniform float uLon,uCloudLon,uCloudOn,uRpx;',
  'uniform vec3 uSun;',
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
  '  float spec=(pow(nh,90.)*.5+pow(nh,18.)*.34)*ocean*(1.-cl);', /* the sun on the sea, in the colour of the water: a white spot read as a torch */
  '  col+=(day*1.9+vec3(.035,.085,.2))*spec*lit;',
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
  /* the cities: one small white light each, set on the sphere here, round and sharp, going out as it passes behind the edge.
     White and nothing else: a hair of shade keeps it apart from the clouds, and a fine ring opens around it, lying on the
     ground. k is when a city's own ring opens, so they answer one another and never all at once. */
  var CV=['attribute vec3 c;attribute float k;uniform float uLon,uDot,uBeat;varying vec2 w;varying vec3 q;',
  'void main(){float co=cos(uLon),so=sin(uLon);vec3 a=vec3(c.x*co-c.z*so,c.y,c.x*so+c.z*co);',
  ' float cl=cos(.38),sl=sin(.38);a=vec3(a.x,a.y*cl-a.z*sl,a.y*sl+a.z*cl);',
  ' float cr=cos(.17),sr=sin(.17);a=vec3(cr*a.x+sr*a.y,-sr*a.x+cr*a.y,a.z);',
  ' w=length(a.xy)>.001?normalize(a.xy):vec2(1.,0.);q=vec3(max(a.z,.2),smoothstep(.02,.27,a.z),min(fract(uBeat+k)*2.2,1.));',
  ' gl_Position=vec4(a.xy*.84,0.,1.);gl_PointSize=uDot*40.;}'].join('\n');
  var CF=['#ifdef GL_FRAGMENT_PRECISION_HIGH','precision highp float;','#else','precision mediump float;','#endif',
  'varying vec2 w;varying vec3 q;',
  'void main(){vec2 p=(gl_PointCoord-.5)*40.;p.y=-p.y;',
  ' float r=length(p),d=length(vec2(dot(p,w)/q.x,dot(p,vec2(-w.y,w.x))));',
  ' float core=1.-smoothstep(1.55,2.35,r);',
  ' float ring=(1.-smoothstep(.25,1.05,abs(d-2.4-13.*q.z)))*(1.-q.z)*smoothstep(0.,.12,q.z)*.62;',
  ' float white=max(core,ring),shade=exp(-r*r/9.)*.42;',
  ' gl_FragColor=vec4(vec3(white),white+shade*(1.-white))*q.y;}'].join('\n');
  /* no status query until the link is done: asking earlier would wait for the compiler */
  function sh(t,s){ var o=gl.createShader(t); gl.shaderSource(o,s); gl.compileShader(o); return o; }
  function prog(v,f){ var p=gl.createProgram(); gl.attachShader(p,v); gl.attachShader(p,f); gl.linkProgram(p); return p; }
  var vs=sh(gl.VERTEX_SHADER,VS), fs=sh(gl.FRAGMENT_SHADER,FS), cvs=sh(gl.VERTEX_SHADER,CV), cfs=sh(gl.FRAGMENT_SHADER,CF);
  var pr=prog(vs,fs), pc=prog(cvs,cfs);
  var par=cb&&gl.getExtension('KHR_parallel_shader_compile');
  if(!cb) return finish();
  (function poll(){ if(gl.isContextLost()) return cb(null); if(!par||(gl.getProgramParameter(pr,par.COMPLETION_STATUS_KHR)&&gl.getProgramParameter(pc,par.COMPLETION_STATUS_KHR))) cb(finish()); else setTimeout(poll,24); })();
  return;
  function finish(){
  if(!gl.getProgramParameter(pr,gl.LINK_STATUS)){ if(window.console) console.warn('Sowld earth shader:',gl.getShaderInfoLog(fs)||gl.getShaderInfoLog(vs)||gl.getProgramInfoLog(pr)); return null; }
  var dots=gl.getProgramParameter(pc,gl.LINK_STATUS); /* without them the planet still turns */
  if(!dots&&window.console) console.warn('Sowld cities shader:',gl.getShaderInfoLog(cvs)||gl.getShaderInfoLog(cfs)||gl.getProgramInfoLog(pc));
  gl.useProgram(pr);
  var buf=gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER,buf); gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,-1,1,1,-1,1,1]),gl.STATIC_DRAW);
  var loc=gl.getAttribLocation(pr,'p'); gl.enableVertexAttribArray(loc);
  function names(p,l){ var u={}; l.forEach(function(k){ u[k]=gl.getUniformLocation(p,k); }); return u; }
  var U=names(pr,['uDay','uNight','uCloud','uLon','uCloudLon','uCloudOn','uRpx','uSun']);
  gl.uniform1i(U.uDay,0); gl.uniform1i(U.uNight,1); gl.uniform1i(U.uCloud,2);
  var sun=[-.8,.3,.52], sl=Math.sqrt(sun[0]*sun[0]+sun[1]*sun[1]+sun[2]*sun[2]); sun=sun.map(function(x){return x/sl;});
  gl.uniform3f(U.uSun,sun[0],sun[1],sun[2]);
  function vec(c){ var o=c[0]*Math.PI/180, l=c[1]*Math.PI/180; return [Math.cos(l)*Math.sin(o),Math.sin(l),Math.cos(l)*Math.cos(o)]; }
  var CT=(opt.cities||window.sxCities).map(vec), UC=null, cbuf=null, ca=0, ck=0;
  if(dots){ UC=names(pc,['uLon','uDot','uBeat']); ca=gl.getAttribLocation(pc,'c'); ck=gl.getAttribLocation(pc,'k');
    /* a ring opens every BEAT seconds in each city, for a little under half of them. None is open on the first frame, which is the poster */
    var data=[]; CT.forEach(function(v,i){ data.push(v[0],v[1],v[2],.47+.53*((.72+i*.618)%1)); });
    cbuf=gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER,cbuf); gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(data),gl.STATIC_DRAW);
    gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA); }
  var LON0=window.sxHome, SPIN=2*Math.PI/100, DRIFT=1/2600, BEAT=6;
  /* DRIFT is in turns, like the map: the clouds cross the land once in 2600 s. It was 2*PI/2600, and they slid over the continents six times too fast. */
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
  function fit(){ var w=opt.size||bw||box.clientWidth||1; var px=opt.px?opt.px(w):Math.round(w*dpr); if(px!==size){ size=px; cv.width=px; cv.height=px; gl.viewport(0,0,px,px); gl.useProgram(pr); gl.uniform1f(U.uRpx,px*.5*.84); if(dots){ gl.useProgram(pc); gl.uniform1f(UC.uDot,opt.dot?opt.dot(px):dpr); } } return w; }
  function draw(t){ fit(); var lon=(LON0-SPIN*t)%(2*Math.PI);
    gl.useProgram(pr); gl.bindBuffer(gl.ARRAY_BUFFER,buf); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc,2,gl.FLOAT,false,0,0);
    gl.uniform1f(U.uLon,lon); gl.uniform1f(U.uCloudLon,-(DRIFT*t%1));
    gl.disable(gl.BLEND); gl.clearColor(0,0,0,0); gl.clear(gl.COLOR_BUFFER_BIT); gl.drawArrays(gl.TRIANGLES,0,6);
    if(dots){ gl.useProgram(pc); gl.bindBuffer(gl.ARRAY_BUFFER,cbuf);
      gl.enableVertexAttribArray(ca); gl.vertexAttribPointer(ca,3,gl.FLOAT,false,16,0); gl.enableVertexAttribArray(ck); gl.vertexAttribPointer(ck,1,gl.FLOAT,false,16,12);
      gl.uniform1f(UC.uLon,lon); gl.uniform1f(UC.uBeat,(t%BEAT)/BEAT);
      gl.enable(gl.BLEND); gl.drawArrays(gl.POINTS,0,CT.length); }
    return lon; }
  return { gl:gl, cv:cv, tex:tex, draw:draw, cloudOn:function(k){ gl.useProgram(pr); gl.uniform1f(U.uCloudOn,k); }, big:function(){ var m=gl.getParameter(gl.MAX_TEXTURE_SIZE)||0; return m>=4096; } };
  }
};
