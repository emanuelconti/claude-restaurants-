/* The screen's height, measured once and frozen as --sp-vh (1% of it, in px), before anything is laid out.
   In the browser inside LinkedIn, Instagram or WhatsApp the app's bars are not drawn over the page: the page itself gets
   taller and shorter as they slide, and vh, svh and dvh with it. The Earth is sized by the height: it grew and shrank
   while the page moved. Measured again only when the width changes (the phone turned round); on a computer, always. */
(function(){var d=document.documentElement,w=-1,t=-1,desk=matchMedia('(hover: hover) and (pointer: fine)').matches;
function set(){var x=innerWidth,y=innerHeight;if(y<200||(x===w&&(!desk||y===t)))return;w=x;t=y;d.style.setProperty('--sp-vh',y/100+'px');d.classList.toggle('sx-low',y<=700)}
set();addEventListener('resize',set);addEventListener('orientationchange',function(){w=-1;setTimeout(set,350)})})();
