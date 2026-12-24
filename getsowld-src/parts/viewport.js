/* The screen's height, measured once and frozen as --sp-vh (1% of it, in px), before anything is laid out.
   In the browser inside LinkedIn, Instagram or WhatsApp the app's bars are not drawn over the page: the page itself gets
   taller and shorter as they slide, and vh, svh and dvh with it. The Earth is sized by the height: it grew and shrank
   while the page moved. Measured again only when the width changes (the phone turned round); on a computer, always.
   --sp-bars: how much taller the page can get on a phone when those bars slide away (never less than it needs, 112 px at
   most, 0 on anything but an upright phone). What is pinned to the screen is made this much taller, or a black band shows
   under it once the bars are gone. */
(function(){var d=document.documentElement,w=-1,t=-1,desk=matchMedia('(hover: hover) and (pointer: fine)').matches;
function set(){var x=innerWidth,y=innerHeight;if(y<200||(x===w&&(!desk||y===t)))return;w=x;t=y;d.style.setProperty('--sp-vh',y/100+'px');d.style.setProperty('--sp-bars',(desk||x>y||x>767?0:Math.max(0,Math.min(112,screen.height-y-64)))+'px');d.classList.toggle('sx-low',y<=700)}
set();addEventListener('resize',set);addEventListener('orientationchange',function(){w=-1;setTimeout(set,350)})})();
