/* Original Staunton-style chess pieces drawn for this site (inline SVG, no image files). */
(function(){
var base='<path d="M11 39.5c0-2.2 1.6-3.3 3.5-3.8h16c1.9.5 3.5 1.6 3.5 3.8v1.3H11z"/><path d="M13.8 35.7c.4-1.7 1.5-2.5 2.7-2.9h12c1.2.4 2.3 1.2 2.7 2.9z"/>';
var P={
p:base+'<path d="M17.2 32.8c2.9-3 3.8-6.6 3.9-11h2.8c.1 4.400 1 8 3.9 11z"/><ellipse cx="22.5" cy="20.8" rx="6" ry="1.9"/><circle cx="22.5" cy="14.3" r="5.4"/>',
r:base+'<path d="M15.800 32.800l1.4-16.300h10.6l1.400 16.300z"/><path d="M13.500 16.500V7.500h4v3h3v-3h4v3h3v-3h4v9l-2.500 2h-13z"/><path class="d" d="M16.500 19.500h12M16 29.500h13"/>',
n:base+'<path d="M14.5 32.800c0-5.500 3.500-8.300 6.300-11.3-2.600.9-4.800 1-6.3 2.700-1.300 1.500-4.3 1.200-4.900-.9-.5-1.900 1.100-3.400 2.400-5.3 1.500-2.300 2.600-5.700 6.200-7.900l.4-4.300 3.200 3.2 2.200-3 1.5 4c6 2.2 8.300 8.600 7.800 14.500-.3 3.700-1.600 5.700-1.6 8.300z"/><circle class="e" cx="17.6" cy="14.4" r="1.25"/><path class="d" d="M11.600 21.600l1.2-.9M26.5 11.800c3.3 3 4.2 8 2.400 13.500"/>',
b:base+'<path d="M17.800 32.800c1.4-2 2.2-3.6 2.4-5.300h4.600c.2 1.7 1 3.3 2.400 5.300z"/><ellipse cx="22.5" cy="27" rx="6.200" ry="1.8"/><path d="M22.500 9c5 3.6 7.600 7.4 7.6 11.2 0 3-1.8 4.6-4 5.500h-7.200c-2.2-.9-4-2.500-4-5.500 0-3.800 2.600-7.600 7.600-11.200z"/><circle cx="22.5" cy="7" r="2.3"/><path class="d" d="M24.800 13.800l-4.300 6.800"/>',
q:base+'<path d="M15.800 32.800c1.6-2.5 2-4.300 2-6h9.400c0 1.700.4 3.5 2 6z"/><path d="M15.500 26.800L10 12.500l6.3 7.500.7-10.800 4 10.300L22.500 8l1.5 11.5 4-10.3.7 10.8 6.3-7.500-5.500 14.300z"/><circle cx="10" cy="11.200" r="2.1"/><circle cx="16.8" cy="7.800" r="2.1"/><circle cx="22.5" cy="6.300" r="2.1"/><circle cx="28.2" cy="7.800" r="2.1"/><circle cx="35" cy="11.200" r="2.1"/><path class="d" d="M17 29.800h11"/>',
k:base+'<path d="M15.800 32.800c1.6-2.5 2-4.3 2-6h9.400c0 1.7.4 3.5 2 6z"/><path d="M16 26.800c-3.5-3.3-6-6.300-5.6-9.800.4-3.400 3.8-4.9 6.900-3.700 2.3.8 3.9 2.7 5.200 4.7 1.3-2 2.900-3.900 5.200-4.7 3.100-1.2 6.500.3 6.9 3.7.4 3.5-2.100 6.500-5.6 9.800z"/><path d="M21 3.500h3v3.3h3.300v3H24V15h-3V9.800h-3.3v-3H21z"/><path class="d" d="M17 29.800h11"/>'};
window.chessPiece=function(c){
  var w=c===c.toUpperCase();
  return '<svg class="pc '+(w?'w':'b')+'" viewBox="0 0 45 45" aria-hidden="true" focusable="false"><g fill="url(#pc'+(w?'W':'B')+')">'+P[c.toLowerCase()]+'</g></svg>';
};
window.chessDefs='<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><linearGradient id="pcW" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fffdf7"/><stop offset="1" stop-color="#d9cdb4"/></linearGradient><linearGradient id="pcB" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5a5654"/><stop offset="1" stop-color="#161412"/></linearGradient></defs></svg>';
})();
