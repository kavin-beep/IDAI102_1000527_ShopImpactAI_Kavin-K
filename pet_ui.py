"""Pip the plant pal: the animated, interactive mascot layer.

Pip is one original vector drawing of a cheerful potted plant (a yellow pot with a face,
leaves that grow with each stage, white cartoon gloves and red sneakers), shaded with
gradients so it reads as a soft 3D toy. Python builds the drawing (so mood and growth stage are decided by the
tested rules in mascot.py); a small script injected once into the page adds:

* a pet icon in the bottom-right corner that pops Pip out with a greeting,
* tips and motivational quotes on click, petting, hugs, dizzy taps, hiding behind its gloves,
  sleepy idling, eyes that follow the pointer and a 3D tilt,
* a centre-stage pop-up whenever the Insights tab opens, showing growth and mood.

Every visual state also has text (aria-labels, bubbles and captions), so meaning never
depends on colour or motion alone. Reduced-motion and the app's motion switch are respected.
"""
import json
from html import escape

import streamlit as st
import streamlit.components.v1 as components

import mascot

# ---------------------------------------------------------------- drawing
PET_SVG = """<svg class="pip" viewBox="0 0 240 262" data-mood="__MOOD__" data-stage="__STAGE__" style="--grow:__GROW__" role="img" aria-label="__LABEL__">
<defs>
<linearGradient id="__P__-pot" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFE9A3"/><stop offset=".55" stop-color="#F7D46B"/><stop offset="1" stop-color="#E9B949"/></linearGradient>
<linearGradient id="__P__-rim" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFEDB0"/><stop offset="1" stop-color="#F3CC5E"/></linearGradient>
<linearGradient id="__P__-leaf" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#4E9A3A"/><stop offset="1" stop-color="#93D46E"/></linearGradient>
<linearGradient id="__P__-shoe" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F0654E"/><stop offset="1" stop-color="#C93C2A"/></linearGradient>
<g id="__P__-lf"><path d="M0 0C-26 -12 -30 -52 0 -76C30 -52 26 -12 0 0Z" fill="url(#__P__-leaf)" stroke="#2B3338" stroke-width="3" stroke-linejoin="round"/><path d="M0 -4L0 -66M0 -22L-10 -32M0 -38L10 -48M0 -52L-7 -59" fill="none" stroke="#2F6B25" stroke-width="2.4" stroke-linecap="round"/></g>
<g id="__P__-fl" fill="#FF8FB0" stroke="#2B3338" stroke-width="2.4"><circle cx="0" cy="-9" r="7"/><circle cx="8.5" cy="-3" r="7"/><circle cx="5.5" cy="7" r="7"/><circle cx="-5.5" cy="7" r="7"/><circle cx="-8.5" cy="-3" r="7"/><circle cx="0" cy="0" r="5" fill="#FFD84D"/></g>
</defs>
<ellipse class="sh-shadow" cx="120" cy="250" rx="70" ry="8"/>
<g class="sh-all">
<g class="sh-smog" aria-hidden="true"><circle cx="38" cy="62" r="17"/><circle cx="56" cy="48" r="21"/><circle cx="196" cy="42" r="19"/><circle cx="212" cy="58" r="14"/><circle cx="28" cy="110" r="12"/></g>
<g class="sh-body">
<g class="sh-legs">
<path class="sh-limb-o" d="M102 212L97 236M138 212L143 236"/><path class="sh-limb" d="M102 212L97 236M138 212L143 236"/>
<g class="sh-shoe sh-shoe-l"><path d="M76 240Q75 228 90 228L104 230Q110 240 105 247L80 247Q75 246 76 240Z" fill="url(#__P__-shoe)"/><path class="sh-sole" d="M79 245L105 245"/><path class="sh-toe" d="M77 238Q80 231 88 231"/><circle cx="96" cy="234" r="1.6"/><circle cx="101" cy="235" r="1.6"/></g>
<g class="sh-shoe sh-shoe-r"><path d="M164 240Q165 228 150 228L136 230Q130 240 135 247L160 247Q165 246 164 240Z" fill="url(#__P__-shoe)"/><path class="sh-sole" d="M161 245L135 245"/><path class="sh-toe" d="M163 238Q160 231 152 231"/><circle cx="144" cy="234" r="1.6"/><circle cx="139" cy="235" r="1.6"/></g>
</g>
<g class="sh-leaves">
<g transform="translate(120 122) rotate(-56)"><g class="sh-leaf sh-leaf-4" style="--side:-1"><use href="#__P__-lf" transform="scale(.78)"/></g></g>
<g transform="translate(120 122) rotate(56)"><g class="sh-leaf sh-leaf-5" style="--side:1"><use href="#__P__-lf" transform="scale(.78)"/></g></g>
<g transform="translate(120 122) rotate(-28)"><g class="sh-leaf sh-leaf-2" style="--side:-1"><use href="#__P__-lf" transform="scale(.98)"/></g></g>
<g transform="translate(120 122) rotate(28)"><g class="sh-leaf sh-leaf-3" style="--side:1"><use href="#__P__-lf" transform="scale(.98)"/></g></g>
<g transform="translate(116 122) rotate(-11)"><g class="sh-leaf sh-leaf-6" style="--side:-.6"><use href="#__P__-lf" transform="scale(1.12)"/></g></g>
<g transform="translate(124 122) rotate(13)"><g class="sh-leaf sh-leaf-7" style="--side:.6"><use href="#__P__-lf" transform="scale(1.06)"/></g></g>
<g transform="translate(120 122)"><g class="sh-leaf sh-leaf-1" style="--side:.25"><use href="#__P__-lf" transform="scale(1.02)"/></g></g>
<g class="sh-seed"><path class="sh-vein" d="M120 122L120 102"/>
<g transform="translate(120 106) rotate(-50)"><use href="#__P__-lf" transform="scale(.42)"/></g><g transform="translate(120 106) rotate(50)"><use href="#__P__-lf" transform="scale(.42)"/></g></g>
<g class="sh-flowers"><g transform="translate(118 40)"><use href="#__P__-fl"/></g><g transform="translate(74 64) scale(.8)"><use href="#__P__-fl"/></g><g transform="translate(168 68) scale(.75)"><use href="#__P__-fl"/></g></g>
</g>
<g class="sh-arms">
<g class="sh-arm sh-arm-l"><path class="sh-limb-o" d="M74 160Q52 150 46 120"/><path class="sh-limb" d="M74 160Q52 150 46 120"/>
<circle class="sh-glove" cx="42" cy="104" r="16"/><path class="sh-cuff" d="M32 118Q44 126 54 116"/><path class="sh-finger" d="M34 98Q40 94 46 98M36 106Q42 102 48 106"/></g>
<g class="sh-arm sh-arm-r"><path class="sh-limb-o" d="M166 160Q188 150 194 120"/><path class="sh-limb" d="M166 160Q188 150 194 120"/>
<circle class="sh-glove" cx="198" cy="104" r="16"/><path class="sh-cuff" d="M208 118Q196 126 186 116"/><path class="sh-finger" d="M206 98Q200 94 194 98M204 106Q198 102 192 106"/></g>
</g>
<g class="sh-pot">
<ellipse cx="120" cy="124" rx="50" ry="8" fill="#6B4423" stroke="#3B2A1A" stroke-width="3.5"/>
<path class="sh-potbody" d="M70 140L170 140L156 211Q154 218 147 218L93 218Q86 218 84 211Z" fill="url(#__P__-pot)"/>
<path d="M150 140L170 140L156 211Q154 218 147 218L140 218Q150 180 150 140Z" fill="#E2AE3C" opacity=".55"/>
<rect class="sh-rim" x="60" y="122" width="120" height="22" rx="9" fill="url(#__P__-rim)"/>
<path d="M68 128L120 128" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" opacity=".7"/>
<path d="M80 150Q78 175 86 200" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" fill="none" opacity=".45"/>
</g>
<g class="sh-head">
<ellipse class="sh-cheek" cx="86" cy="184" rx="9" ry="5.5"/><ellipse class="sh-cheek" cx="154" cy="184" rx="9" ry="5.5"/>
<g class="sh-eye sh-eye-l"><g class="sh-pupil"><ellipse cx="102" cy="168" rx="8" ry="11" fill="#2A1C10"/><circle class="sh-shine" cx="99" cy="163" r="3.4" fill="#FFFFFF"/><circle cx="105" cy="173" r="1.5" fill="#FFFFFF"/>
<path class="sh-star" d="M99 157L100.4 161.6L105 163L100.4 164.4L99 169L97.6 164.4L93 163L97.6 161.6Z"/></g>
<ellipse class="sh-lid" cx="102" cy="167" rx="10.5" ry="13" fill="#F9DD80"/></g>
<g class="sh-eye sh-eye-r"><g class="sh-pupil"><ellipse cx="138" cy="168" rx="8" ry="11" fill="#2A1C10"/><circle class="sh-shine" cx="135" cy="163" r="3.4" fill="#FFFFFF"/><circle cx="141" cy="173" r="1.5" fill="#FFFFFF"/>
<path class="sh-star" d="M135 157L136.4 161.6L141 163L136.4 164.4L135 169L133.6 164.4L129 163L133.6 161.6Z"/></g>
<ellipse class="sh-lid" cx="138" cy="167" rx="10.5" ry="13" fill="#F9DD80"/></g>
<g class="sh-over sh-hearts"><path d="M102 178C89 170 90 157 97 158C99.5 158 102 160 102 163C102 160 104.5 158 107 158C114 157 115 170 102 178Z"/><path d="M138 178C125 170 126 157 133 158C135.5 158 138 160 138 163C138 160 140.5 158 143 158C150 157 151 170 138 178Z"/></g>
<g class="sh-over sh-spiral"><path d="M102 168m-2 0a2 2 0 1 1 4 0a5 5 0 1 1 -9 0a8 8 0 1 1 15 0"/><path d="M138 168m-2 0a2 2 0 1 1 4 0a5 5 0 1 1 -9 0a8 8 0 1 1 15 0"/></g>
<g class="sh-over sh-squint"><path d="M93 171Q102 158 111 171"/><path d="M129 171Q138 158 147 171"/></g>
<g class="sh-over sh-closed"><path d="M93 167Q102 175 111 167"/><path d="M129 167Q138 175 147 167"/></g>
<g class="sh-brow"><path d="M89 153L111 145"/><path d="M151 153L129 145"/></g>
<path class="sh-mouth m-thriving" d="M103 182Q120 206 137 182Q120 189 103 182Z"/>
<path class="sh-tongue m-thriving" d="M111 195Q120 202 129 195Q120 190 111 195Z"/>
<path class="sh-mouth m-happy" d="M107 183Q120 200 133 183Q120 189 107 183Z"/>
<path class="sh-line m-calm" d="M110 187Q120 195 130 187"/>
<path class="sh-line m-worried" d="M105 193Q110 187 115 193T125 193T135 191"/>
<path class="sh-line m-sad" d="M108 198Q120 185 132 198"/>
<ellipse class="sh-mouth m-distressed" cx="120" cy="195" rx="7.5" ry="9.5"/>
<ellipse class="sh-mouth m-surprised" cx="120" cy="193" rx="5.5" ry="7"/>
<path class="sh-mouth m-love" d="M103 182Q120 204 137 182Q120 190 103 182Z"/>
<g class="sh-tears"><path d="M95 178Q91 188 95 192Q99 188 95 178Z"/><path d="M145 178Q141 188 145 192Q149 188 145 178Z"/></g>
<path class="sh-sweat" d="M164 144Q156 158 164 162Q172 158 164 144Z"/>
</g>
<g class="sh-arms-hide">
<path class="sh-limb-o" d="M74 160Q76 182 96 176M166 160Q164 182 144 176"/><path class="sh-limb" d="M74 160Q76 182 96 176M166 160Q164 182 144 176"/>
<circle class="sh-glove" cx="102" cy="168" r="15"/><circle class="sh-glove" cx="138" cy="168" r="15"/>
<path class="sh-finger" d="M94 164Q100 160 106 164M134 164Q140 160 146 164"/>
</g>
</g>
<g class="sh-sparkles" aria-hidden="true"><path d="M24 150L28 160L38 164L28 168L24 178L20 168L10 164L20 160Z"/><path d="M218 150L221 158L229 161L221 164L218 172L215 164L207 161L215 158Z"/><path d="M200 24L202 30L208 32L202 34L200 40L198 34L192 32L198 30Z"/></g>
<g class="sh-zzz" aria-hidden="true"><text x="180" y="100">z</text><text x="196" y="80">z</text><text x="212" y="58">Z</text></g>
</g>
</svg>"""


def pet_svg(prefix, mood, stage, label=None, min_scale=0.0):
    """Build one Pip drawing with unique gradient ids, mood and growth stage."""
    if mood not in mascot.MOOD_KEYS:
        raise ValueError(f"Unknown mood: {mood}")
    label = label or f"{mascot.NAME} the plant pal, {mascot.MOOD_LABELS[mood].lower()}, growth stage {stage['label']}"
    return (PET_SVG.replace("__P__", prefix).replace("__MOOD__", mood).replace("__STAGE__", stage["key"])
            .replace("__GROW__", f"{max(stage['scale'], min_scale):.2f}").replace("__LABEL__", escape(label)))


# ---------------------------------------------------------------- styles
PET_CSS = r"""<style>
.pip {display:block;width:100%;height:auto;overflow:visible;--lid:0;--px:0;--py:0;--ink:#2B3338;}
.pip .sh-shadow {fill:rgba(59,42,26,.18);}
.pip .sh-all {transform-box:view-box;transform-origin:120px 250px;transform:scale(var(--grow,1));transition:transform .9s cubic-bezier(.34,1.56,.64,1);}
.pip .sh-body {transform-box:view-box;transform-origin:120px 250px;}
.pip .sh-potbody,.pip .sh-rim,.pip .sh-shoe > path:first-child,.pip .sh-glove {stroke:var(--ink);stroke-width:3.5;stroke-linejoin:round;}
.pip .sh-vein {fill:none;stroke:#2F6B25;stroke-width:2.4;stroke-linecap:round;}
.pip .sh-limb-o {fill:none;stroke:var(--ink);stroke-width:13;stroke-linecap:round;}
.pip .sh-limb {fill:none;stroke:#F7D46B;stroke-width:7.5;stroke-linecap:round;}
.pip .sh-glove {fill:#FFFFFF;}
.pip .sh-cuff,.pip .sh-finger {fill:none;stroke:var(--ink);stroke-width:2.6;stroke-linecap:round;}
.pip .sh-sole {stroke:#FFFFFF;stroke-width:4;stroke-linecap:round;}
.pip .sh-toe {fill:none;stroke:#FFFFFF;stroke-width:3;stroke-linecap:round;opacity:.85;}
.pip .sh-shoe circle {fill:#FFFFFF;}
.pip .sh-cheek {fill:#F59AA0;opacity:.75;transition:opacity .3s;}
.pip .sh-pupil {transform:translate(calc(var(--px)*4px),calc(var(--py)*3px));transition:transform .12s linear;}
.pip .sh-star {fill:#FFFFFF;display:none;}
.pip .sh-lid {transform-box:fill-box;transform-origin:50% 0;transform:scaleY(var(--lid));}
.pip .sh-over,.pip .sh-brow,.pip .sh-mouth,.pip .sh-line,.pip .sh-tongue,.pip .sh-tears,.pip .sh-sweat,.pip .sh-arms-hide,
.pip .sh-smog,.pip .sh-sparkles,.pip .sh-zzz,.pip .sh-seed,.pip .sh-flowers,.pip .sh-leaf {display:none;}
.pip .sh-mouth {fill:#5A2416;stroke:var(--ink);stroke-width:2.5;stroke-linejoin:round;}
.pip .sh-tongue {fill:#FF7E8E;}
.pip .sh-line {fill:none;stroke:var(--ink);stroke-width:4;stroke-linecap:round;stroke-linejoin:round;}
.pip .sh-brow path {fill:none;stroke:var(--ink);stroke-width:4;stroke-linecap:round;}
.pip .sh-hearts path {fill:#FF4F7B;stroke:var(--ink);stroke-width:2;}
.pip .sh-spiral path {fill:none;stroke:var(--ink);stroke-width:2.6;stroke-linecap:round;}
.pip .sh-squint path,.pip .sh-closed path {fill:none;stroke:var(--ink);stroke-width:4.5;stroke-linecap:round;}
.pip .sh-tears path {fill:#8FD3FF;stroke:#2F7FB8;stroke-width:1.5;}
.pip .sh-sweat {fill:#BEE7FF;stroke:#2F7FB8;stroke-width:1.6;}
.pip .sh-smog circle {fill:#8D8A80;opacity:.5;}
.pip .sh-sparkles path {fill:#FFD84D;stroke:var(--ink);stroke-width:1.6;}
.pip .sh-zzz text {font:700 20px 'Fredoka','Nunito',sans-serif;fill:#6A8FD8;}
.pip .sh-leaf {transform-box:fill-box;transform-origin:50% 100%;transition:transform .8s cubic-bezier(.34,1.56,.64,1),filter .6s;}
.pip .sh-leaves {transform-box:view-box;transform-origin:120px 124px;transition:filter .6s;}

/* moods */
.pip[data-mood="thriving"] .m-thriving,.pip[data-mood="happy"] .m-happy,.pip[data-mood="calm"] .m-calm,
.pip[data-mood="worried"] .m-worried,.pip[data-mood="sad"] .m-sad,.pip[data-mood="distressed"] .m-distressed {display:inline;}
.pip[data-mood="thriving"] .sh-star,.pip[data-mood="thriving"] .sh-sparkles {display:inline;}
.pip[data-mood="thriving"] .sh-shine {display:none;}
.pip[data-mood="calm"] {--lid:.36;}
.pip[data-mood="worried"] .sh-brow,.pip[data-mood="worried"] .sh-sweat {display:inline;}
.pip[data-mood="worried"] .sh-leaf {transform:rotate(calc(var(--side) * 10deg));}
.pip[data-mood="sad"] {--lid:.3;}
.pip[data-mood="sad"] .sh-brow,.pip[data-mood="sad"] .sh-tears {display:inline;}
.pip[data-mood="sad"] .sh-leaf {transform:rotate(calc(var(--side) * 26deg)) scaleY(.92);}
.pip[data-mood="sad"] .sh-leaves {filter:sepia(.35) saturate(.75);}
.pip[data-mood="distressed"] {--lid:.22;}
.pip[data-mood="distressed"] .sh-brow,.pip[data-mood="distressed"] .sh-tears,.pip[data-mood="distressed"] .sh-smog,.pip[data-mood="distressed"] .sh-sweat {display:inline;}
.pip[data-mood="distressed"] .sh-leaf {transform:rotate(calc(var(--side) * 48deg)) scaleY(.82);}
.pip[data-mood="distressed"] .sh-leaves {filter:sepia(.85) saturate(.6) hue-rotate(-15deg);}
.pip[data-mood="distressed"] .sh-pot {filter:saturate(.6);}

/* growth stages: more leaves, then flowers */
.pip[data-stage="seed"] .sh-seed {display:inline;}
.pip[data-stage="seedling"] .sh-leaf-2,.pip[data-stage="seedling"] .sh-leaf-3 {display:inline;}
.pip[data-stage="sapling"] .sh-leaf-1,.pip[data-stage="sapling"] .sh-leaf-2,.pip[data-stage="sapling"] .sh-leaf-3 {display:inline;}
.pip[data-stage="leafy"] .sh-leaf-1,.pip[data-stage="leafy"] .sh-leaf-2,.pip[data-stage="leafy"] .sh-leaf-3,
.pip[data-stage="leafy"] .sh-leaf-4,.pip[data-stage="leafy"] .sh-leaf-5 {display:inline;}
.pip[data-stage="blooming"] .sh-leaf,.pip[data-stage="blooming"] .sh-flowers {display:inline;}

/* interaction overlays (set by the page script; they win over the mood) */
.pip[data-fx] .sh-mouth,.pip[data-fx] .sh-line,.pip[data-fx] .sh-tongue,.pip[data-fx] .sh-tears,.pip[data-fx] .sh-sweat,.pip[data-fx] .sh-brow {display:none;}
.pip[data-fx="love"] .sh-hearts,.pip[data-fx="love"] .m-love {display:inline;}
.pip[data-fx="love"] .sh-pupil,.pip[data-fx="love"] .sh-lid {display:none;}
.pip[data-fx="love"] .sh-cheek {opacity:1;}
.pip[data-fx="dizzy"] .sh-spiral,.pip[data-fx="dizzy"] .m-worried {display:inline;}
.pip[data-fx="dizzy"] .sh-pupil,.pip[data-fx="dizzy"] .sh-lid {display:none;}
.pip[data-fx="happy"] .sh-squint,.pip[data-fx="happy"] .m-thriving {display:inline;}
.pip[data-fx="happy"] .sh-eye {display:none;}
.pip[data-fx="sleepy"] .sh-closed,.pip[data-fx="sleepy"] .sh-zzz,.pip[data-fx="sleepy"] .m-calm {display:inline;}
.pip[data-fx="sleepy"] .sh-eye {display:none;}
.pip[data-fx="surprised"] .m-surprised {display:inline;}
.pip[data-fx="shell"] .sh-arms-hide,.pip[data-fx="shell"] .m-calm {display:inline;}
.pip[data-fx="shell"] .sh-arms {display:none;}

@media (prefers-reduced-motion:no-preference) {
  .pip .sh-body {animation:sh-breathe 3.4s ease-in-out infinite;}
  .pip .sh-leaves {animation:sh-sway 4s ease-in-out infinite;}
  .pip .sh-arm-l {transform-box:fill-box;transform-origin:100% 100%;animation:sh-wave-l 1.8s ease-in-out infinite;}
  .pip .sh-arm-r {transform-box:fill-box;transform-origin:0% 100%;animation:sh-wave-r 1.8s ease-in-out infinite .9s;}
  .pip .sh-lid {animation:sh-blink 5.2s infinite;}
  .pip .sh-eye-r .sh-lid {animation-delay:.04s;}
  .pip .sh-tears path {animation:sh-tear 1.6s ease-in infinite;}
  .pip .sh-tears path:nth-child(2) {animation-delay:.5s;}
  .pip .sh-sweat {animation:sh-tear 2.4s ease-in infinite;}
  .pip .sh-smog circle {animation:sh-smog 6s ease-in-out infinite alternate;}
  .pip .sh-smog circle:nth-child(2n) {animation-duration:8s;}
  .pip .sh-sparkles path {transform-box:fill-box;transform-origin:center;animation:sh-twinkle 1.8s ease-in-out infinite;}
  .pip .sh-sparkles path:nth-child(2) {animation-delay:.6s;} .pip .sh-sparkles path:nth-child(3) {animation-delay:1.2s;}
  .pip .sh-zzz text {animation:sh-zzz 2.4s ease-in-out infinite;}
  .pip .sh-zzz text:nth-child(2) {animation-delay:.4s;} .pip .sh-zzz text:nth-child(3) {animation-delay:.8s;}
  .pip .sh-hearts path {transform-box:fill-box;transform-origin:center;animation:sh-beat .7s ease-in-out infinite;}
  .pip .sh-spiral path {transform-box:fill-box;transform-origin:center;animation:sh-spin2 1s linear infinite;}
  .pip .sh-flowers > g {animation:sh-twinkle 3s ease-in-out infinite;}
  .pip[data-mood="distressed"] .sh-head {animation:sh-cough 2.8s ease-in-out infinite;}
  .pip[data-mood="thriving"] .sh-body {animation:sh-hop 1.6s cubic-bezier(.34,1.56,.64,1) infinite;}
  .pip[data-mood="sad"] .sh-arm,.pip[data-mood="distressed"] .sh-arm,.pip[data-mood="worried"] .sh-arm {animation-duration:4s;}
}
@keyframes sh-breathe {0%,100% {transform:scale(1,1);} 50% {transform:scale(1.015,1.03);}}
@keyframes sh-hop {0%,60%,100% {transform:translateY(0) scale(1,1);} 30% {transform:translateY(-12px) scale(.98,1.04);} 70% {transform:translateY(0) scale(1.05,.95);}}
@keyframes sh-sway {0%,100% {transform:rotate(-3deg);} 50% {transform:rotate(3deg);}}
@keyframes sh-wave-l {0%,100% {transform:rotate(0);} 50% {transform:rotate(-16deg);}}
@keyframes sh-wave-r {0%,100% {transform:rotate(0);} 50% {transform:rotate(16deg);}}
@keyframes sh-blink {0%,90%,100% {transform:scaleY(var(--lid));} 94% {transform:scaleY(1);}}
@keyframes sh-tear {0% {transform:translateY(0);opacity:0;} 15% {opacity:1;} 100% {transform:translateY(24px);opacity:0;}}
@keyframes sh-smog {from {transform:translate(0,0);} to {transform:translate(10px,-8px);}}
@keyframes sh-twinkle {0%,100% {transform:scale(.7);opacity:.6;} 50% {transform:scale(1.1);opacity:1;}}
@keyframes sh-zzz {0% {transform:translate(0,0);opacity:0;} 30% {opacity:1;} 100% {transform:translate(8px,-14px);opacity:0;}}
@keyframes sh-beat {0%,100% {transform:scale(1);} 50% {transform:scale(1.18);}}
@keyframes sh-spin2 {to {transform:rotate(360deg);}}
@keyframes sh-cough {0%,70%,100% {transform:translate(0,0);} 75% {transform:translate(-3px,2px);} 80% {transform:translate(3px,-1px);} 85% {transform:translate(-2px,1px);}}

/* ---------- Insights stage (rendered inside the page) ---------- */
.pip-inline {display:grid;grid-template-columns:minmax(220px,330px) 1fr;gap:40px;align-items:center;padding:34px 38px;border-radius:6px;position:relative;
  background:radial-gradient(55% 75% at 24% 55%,rgba(255,255,255,.10),transparent 70%),var(--si-surface);border:1px solid var(--si-line);}
.pip-inline .pip-stagebox {position:relative;max-width:330px;width:100%;margin:0 auto;cursor:pointer;perspective:900px;}
.pip-inline .pip-stagebox .pip {transition:transform .4s cubic-bezier(.16,1,.3,1);}
.pip-inline .sh-kicker {display:inline-flex;align-items:center;gap:8px;font-size:.82rem;font-weight:500;color:var(--si-ink);margin:0 0 14px;padding:7px 14px;border-radius:6px;background:var(--si-chip);}
.pip-inline h3 {margin:0 0 6px;font-size:clamp(1.7rem,2.6vw,2.4rem);}
.pip-inline .sh-comment {font-size:.98rem;line-height:1.65;color:var(--si-muted);margin:8px 0 20px;max-width:560px;}
.sh-meter-label {display:flex;justify-content:space-between;gap:10px;font-size:.7rem;font-weight:600;letter-spacing:.16em;text-transform:uppercase;color:var(--si-muted);margin:16px 0 8px;}
.sh-moodbar {position:relative;height:6px;border-radius:999px;background:linear-gradient(90deg,#E07A6B 0%,#E9A06A 22%,#E8C872 38%,#A9C3D6 52%,#9FD0B0 72%,#7FD3A0 100%);}
.sh-moodbar i {position:absolute;top:50%;width:30px;height:30px;border-radius:50%;transform:translate(-50%,-50%);background:var(--si-solid);border:1px solid var(--si-line-2);
  box-shadow:0 8px 18px rgba(0,0,0,.35);display:grid;place-items:center;font-style:normal;font-size:.9rem;}
.sh-moodbar-scale {display:flex;justify-content:space-between;margin-top:10px;font-size:.74rem;color:var(--si-dim);}
.sh-growbar {height:2px;background:var(--si-line-2);position:relative;}
.sh-growbar i {position:absolute;left:0;top:-1px;height:4px;background:var(--si-ink);}
.sh-stages {display:flex;gap:6px;flex-wrap:wrap;margin-top:16px;}
.sh-stages span {padding:6px 12px;border-radius:6px;font-size:.78rem;font-weight:500;color:var(--si-dim);background:var(--si-chip);}
.sh-stages span.on {background:var(--si-ink);color:var(--si-solid);}
.sh-stages span.done {color:var(--si-ink);}
.pip-inline-bubble {position:absolute;left:50%;top:-6px;transform:translate(-50%,-100%);min-width:200px;max-width:280px;padding:11px 14px;border-radius:6px;
  background:#F2F5F6;color:#27323A;font-size:.86rem;line-height:1.45;box-shadow:0 18px 40px rgba(0,0,0,.35);opacity:0;pointer-events:none;transition:opacity .3s,transform .3s;}
.pip-inline-bubble.show {opacity:1;transform:translate(-50%,-108%);}
@media (max-width:760px) {.pip-inline {grid-template-columns:1fr;padding:22px;text-align:center;}}

/* ---------- floating dock (added to the page by the script) ---------- */
#pip-root {position:fixed;right:24px;bottom:22px;z-index:99990;font-family:'DM Sans',system-ui,sans-serif;color:#EEF2F4;}
#pip-root[hidden] {display:none!important;}
.pip-launcher {position:relative;width:64px;height:64px;border-radius:6px;border:1px solid rgba(255,255,255,.14);cursor:pointer;display:grid;place-items:center;
  background:#5B6B74;box-shadow:0 18px 40px rgba(0,0,0,.35);transition:transform .35s cubic-bezier(.34,1.56,.64,1),background .2s;}
.pip-launcher:hover {transform:translateY(-3px);background:#66777F;}
.pip-launcher:focus-visible {outline:2px solid #DCE6EA;outline-offset:4px;}
.pip-launcher svg {width:40px;height:40px;}
.pip-launcher .pip-dot {position:absolute;right:-4px;top:-4px;width:14px;height:14px;border-radius:50%;border:2px solid #3E4B53;background:var(--sh-mood,#7FD3A0);}
.pip-launcher .pip-hint {position:absolute;right:76px;top:50%;transform:translateY(-50%);white-space:nowrap;padding:8px 13px;border-radius:6px;font-size:.8rem;font-weight:500;
  background:#F2F5F6;color:#27323A;box-shadow:0 12px 28px rgba(0,0,0,.3);opacity:0;pointer-events:none;transition:opacity .3s;}
.pip-launcher:hover .pip-hint,#pip-root.nudge .pip-hint {opacity:1;}
#pip-root.open .pip-hint {display:none;}
.pip-pop {position:absolute;right:0;bottom:82px;width:292px;padding:16px;border-radius:8px;background:rgba(62,75,83,.97);border:1px solid rgba(255,255,255,.1);
  box-shadow:0 34px 70px rgba(0,0,0,.45);backdrop-filter:blur(14px);transform-origin:90% 100%;transform:scale(.2) translateY(40px);opacity:0;pointer-events:none;
  transition:transform .55s cubic-bezier(.34,1.56,.64,1),opacity .3s;}
#pip-root.open .pip-pop {transform:none;opacity:1;pointer-events:auto;}
.pip-pop::before {content:"/ PIP";display:block;font-size:.66rem;letter-spacing:.2em;color:#A9B6BD;margin-bottom:10px;}
.pip-bubble {padding:11px 13px;border-radius:6px;background:#F2F5F6;color:#27323A;font-size:.87rem;line-height:1.5;position:relative;margin-bottom:6px;min-height:44px;}
.pip-bubble::after {content:"";position:absolute;left:50%;bottom:-6px;width:12px;height:12px;background:#F2F5F6;transform:translateX(-50%) rotate(45deg);}
.pip-bubble b {display:block;font-weight:700;font-size:.8rem;color:#3E7A5A;margin-bottom:2px;}
.pip-bubble p {margin:0;}
.pip-bubble.pop {animation:sh-bubble .45s cubic-bezier(.34,1.56,.64,1);}
.pip-body {width:176px;margin:4px auto 0;cursor:pointer;perspective:700px;outline:none;touch-action:manipulation;}
.pip-body:focus-visible {outline:2px solid #DCE6EA;outline-offset:4px;border-radius:6px;}
.pip-body .pip,.pip-center-art .pip {transition:transform .25s ease-out;}
.pip-meter {margin:2px 0 12px;}
.pip-meter-lbl {display:flex;justify-content:space-between;font-size:.72rem;color:#A9B6BD;margin-bottom:7px;letter-spacing:.04em;}
.pip-meter-bar {height:2px;background:rgba(255,255,255,.14);position:relative;}
.pip-meter-bar i {position:absolute;left:0;top:-1px;height:4px;background:var(--sh-mood,#7FD3A0);transition:width .8s cubic-bezier(.16,1,.3,1);}
.pip-actions {display:grid;grid-template-columns:1fr 1fr 1fr auto;gap:6px;}
.pip-actions button {border:0;background:#56666F;color:#EEF2F4;border-radius:5px;padding:8px 6px;font:500 .78rem 'DM Sans',sans-serif;cursor:pointer;transition:background .2s,transform .2s;}
.pip-actions button:hover {background:#6A7B84;transform:translateY(-1px);}
.pip-actions button:focus-visible {outline:2px solid #DCE6EA;outline-offset:2px;}
.pip-particle {position:fixed;z-index:99999;pointer-events:none;font-size:20px;animation:sh-float 1.3s ease-out forwards;}
.pip-ripple {position:fixed;z-index:99998;pointer-events:none;width:12px;height:12px;border-radius:50%;border:1px solid rgba(255,255,255,.7);transform:translate(-50%,-50%);animation:sh-ripple .8s ease-out forwards;}
.anim-jump .pip {animation:sh-jump .7s cubic-bezier(.34,1.56,.64,1);}
.anim-spin .pip {animation:sh-spin3d .9s cubic-bezier(.16,1,.3,1);}
.anim-wiggle .pip {animation:sh-wiggle .6s ease-in-out;}
.anim-squish .pip {animation:sh-squish .7s cubic-bezier(.34,1.56,.64,1);}
.anim-shake .pip {animation:sh-shake .6s ease-in-out;}
@keyframes sh-jump {0%,100% {transform:translateY(0);} 40% {transform:translateY(-28px) scale(1.04,.96);} 70% {transform:translateY(0) scale(1.06,.92);}}
@keyframes sh-spin3d {from {transform:rotateY(0);} to {transform:rotateY(360deg);}}
@keyframes sh-wiggle {0%,100% {transform:rotate(0);} 25% {transform:rotate(-9deg);} 75% {transform:rotate(9deg);}}
@keyframes sh-squish {0%,100% {transform:scale(1);} 35% {transform:scale(1.14,.82);} 65% {transform:scale(.92,1.1);}}
@keyframes sh-shake {0%,100% {transform:translateX(0);} 20%,60% {transform:translateX(-8px);} 40%,80% {transform:translateX(8px);}}
@keyframes sh-float {0% {transform:translate(-50%,0) scale(.6);opacity:0;} 15% {opacity:1;} 100% {transform:translate(calc(-50% + var(--dx,0px)),-90px) scale(1.2);opacity:0;}}
@keyframes sh-ripple {to {width:140px;height:140px;opacity:0;}}
@keyframes sh-bubble {from {transform:scale(.9);opacity:.3;}}
@keyframes sh-nudge {0%,100% {transform:rotate(0);} 20% {transform:rotate(-12deg);} 40% {transform:rotate(10deg);} 60% {transform:rotate(-5deg);}}
#pip-root.nudge .pip-launcher {animation:sh-nudge 1s ease-in-out 2;}

/* centre-stage pop-up for Insights */
.pip-overlay {--si-ink:#EEF2F4;--si-muted:#A9B6BD;--si-dim:#8696A0;--si-line-2:rgba(255,255,255,.16);--si-solid:#3E4B53;font-family:'DM Sans',system-ui,sans-serif;color:#EEF2F4;
  position:fixed;inset:0;z-index:99995;display:grid;place-items:center;background:radial-gradient(60% 60% at 50% 45%,rgba(90,106,115,.55),rgba(30,37,42,.86));backdrop-filter:blur(6px);
  opacity:0;pointer-events:none;transition:opacity .4s;}
.pip-overlay.show {opacity:1;pointer-events:auto;}
.pip-center {width:min(92vw,470px);text-align:center;padding:26px 28px 24px;border-radius:8px;background:linear-gradient(180deg,#56666F,#46555D);border:1px solid rgba(255,255,255,.12);
  box-shadow:0 50px 100px rgba(0,0,0,.5);transform:scale(.3) translateY(60px);transition:transform .7s cubic-bezier(.34,1.56,.64,1);}
.pip-overlay.show .pip-center {transform:none;}
.pip-center .sh-kick {font-size:.68rem;font-weight:600;letter-spacing:.2em;text-transform:uppercase;color:#A9B6BD;}
.pip-center h2 {font:600 1.75rem 'DM Sans',sans-serif;margin:10px 0 4px;color:#FFFFFF;letter-spacing:-.02em;}
.pip-center .sh-stage-name {font-size:.9rem;color:#C5D0D5;margin:0;}
.pip-center-art {width:min(64vw,230px);margin:6px auto 0;cursor:pointer;perspective:900px;}
.pip-center .pip-bubble {text-align:left;margin:4px 0 12px;}
.pip-center .pip-bubble::after {top:-6px;bottom:auto;}
.pip-center .sh-row {text-align:left;}
.pip-center .pip-close {margin-top:20px;border:0;border-radius:5px;padding:13px 26px;font:500 .95rem 'DM Sans',sans-serif;cursor:pointer;color:#EEF2F4;background:#6A7B84;transition:background .2s;}
.pip-center .pip-close:hover {background:#788A93;}
.pip-center .pip-close:focus-visible {outline:2px solid #DCE6EA;outline-offset:3px;}
.pip-still .pip *,.pip-still.pip *,#pip-root.pip-still * {animation:none!important;}
@media (max-width:760px) {#pip-root {right:12px;bottom:12px;} .pip-launcher {width:54px;height:54px;} .pip-pop {width:min(84vw,280px);}}
@media (prefers-reduced-motion:reduce) {#pip-root *,.pip-overlay * {animation:none!important;transition:none!important;}}
</style>"""

POT_ICON = ('<svg viewBox="0 0 64 64" aria-hidden="true"><g stroke="#2B3338" stroke-width="3" stroke-linejoin="round">'
            '<path d="M32 30C22 24 20 12 28 6C36 12 36 24 32 30Z" fill="#8FD06E"/><path d="M32 30C40 20 52 20 56 26C50 34 40 34 32 30Z" fill="#5DAA4B"/>'
            '<path d="M32 30C24 22 12 22 8 28C14 35 24 34 32 30Z" fill="#9EDA7C"/>'
            '<rect x="14" y="30" width="36" height="9" rx="4" fill="#FFE9A3"/><path d="M18 39H46L42 58H22Z" fill="#F7D46B"/></g>'
            '<circle cx="27" cy="46" r="2.2" fill="#2B3338"/><circle cx="37" cy="46" r="2.2" fill="#2B3338"/>'
            '<path d="M28 51Q32 55 36 51" fill="none" stroke="#2B3338" stroke-width="2.4" stroke-linecap="round"/></svg>')


# Runs inside the Streamlit page (injected once); later reruns only call __pip.update(data).
PET_CORE = r"""
(function(){
  const P = window, D = document;
  if (P.__pip) return;
  const reduce = P.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const S = P.__pip = {data:null, tip:-1, quote:-1, fx:null, fxTimer:0, lastTab:'', clicks:[], idle:0, greeted:false};

  const root = D.createElement('div'); root.id = 'pip-root'; root.hidden = true;
  root.innerHTML = `
    <div class="pip-pop" id="pip-pop" role="dialog" aria-label="Pip the plant pal" aria-hidden="true">
      <div class="pip-bubble" role="status" aria-live="polite"><b class="pip-title">Pip</b><p class="pip-msg"></p></div>
      <div class="pip-body" tabindex="0" role="button" aria-label="Tap Pip for an eco tip. Double-tap to make Pip hide behind its gloves."></div>
      <div class="pip-meter"><div class="pip-meter-lbl"><span class="lbl">Mood</span><span class="val"></span></div><div class="pip-meter-bar"><i></i></div></div>
      <div class="pip-actions"><button type="button" data-act="tip">💡 Tip</button><button type="button" data-act="quote">✨ Quote</button>
        <button type="button" data-act="pet">🤗 Pet</button><button type="button" data-act="close" aria-label="Hide Pip">✕</button></div>
    </div>
    <button type="button" class="pip-launcher" aria-label="Open Pip the plant pal" aria-expanded="false" aria-controls="pip-pop">__ICON__<i class="pip-dot"></i><span class="pip-hint">Pip wants to say hi!</span></button>`;
  const overlay = D.createElement('div'); overlay.className = 'pip-overlay'; overlay.setAttribute('aria-hidden','true');
  overlay.innerHTML = `
    <div class="pip-center" role="dialog" aria-modal="true" aria-labelledby="pip-ov-title">
      <div class="sh-kick">Insights · Pip's growth check</div>
      <h2 id="pip-ov-title"></h2><p class="sh-stage-name"></p>
      <div class="pip-center-art" role="button" tabindex="0" aria-label="Tap Pip for a tip"></div>
      <div class="pip-bubble" role="status" aria-live="polite"><b class="pip-title">Pip says</b><p class="pip-msg"></p></div>
      <div class="sh-row"><div class="sh-meter-label"><span>Mood</span><span class="ov-mood"></span></div><div class="sh-moodbar"><i class="ov-pin">🪴</i></div></div>
      <div class="sh-row"><div class="sh-meter-label"><span>Growth</span><span class="ov-grow"></span></div><div class="sh-growbar"><i class="ov-growbar"></i></div></div>
      <button type="button" class="pip-close">Back to my corner 🪴</button>
    </div>`;
  D.body.appendChild(root); D.body.appendChild(overlay);

  const $ = (sel, el) => (el || root).querySelector(sel);
  const pop = $('#pip-pop'), launcher = $('.pip-launcher'), body = $('.pip-body'), bubble = $('.pip-bubble');
  const art = overlay.querySelector('.pip-center-art'), ovBubble = overlay.querySelector('.pip-bubble');

  function svgs(){ return D.querySelectorAll('svg.pip'); }
  function say(el, title, text){
    const b = el || bubble; b.querySelector('.pip-title').textContent = title || 'Pip';
    b.querySelector('.pip-msg').textContent = text; b.classList.remove('pop'); void b.offsetWidth; b.classList.add('pop');
  }
  function setFx(fx, ms){
    clearTimeout(S.fxTimer); S.fx = fx;
    svgs().forEach(s => { if (fx) s.setAttribute('data-fx', fx); else s.removeAttribute('data-fx'); });
    if (fx && ms) S.fxTimer = setTimeout(()=>setFx(null), ms);
  }
  function animate(el, name){ el.classList.remove('anim-jump','anim-spin','anim-wiggle','anim-squish','anim-shake'); void el.offsetWidth; el.classList.add('anim-' + name);
    setTimeout(()=>el.classList.remove('anim-' + name), 950); }
  function particles(x, y, set, n){
    if (reduce || (S.data && !S.data.motion)) return;
    for (let i = 0; i < (n || 6); i++) {
      const p = D.createElement('span'); p.className = 'pip-particle'; p.textContent = set[i % set.length];
      p.style.left = (x + (Math.random() - .5) * 50) + 'px'; p.style.top = (y + (Math.random() - .5) * 20) + 'px';
      p.style.setProperty('--dx', ((Math.random() - .5) * 80) + 'px'); p.style.animationDelay = (i * 60) + 'ms';
      D.body.appendChild(p); setTimeout(()=>p.remove(), 1600);
    }
  }
  function ripple(x, y){ if (reduce) return; const r = D.createElement('span'); r.className = 'pip-ripple'; r.style.left = x + 'px'; r.style.top = y + 'px';
    D.body.appendChild(r); setTimeout(()=>r.remove(), 800); }
  const bad = () => S.data && ['worried','sad','distressed'].includes(S.data.mood);
  const heartsFor = () => bad() ? ['💧','💨','🫧'] : ['💚','✨','🌿','🌸'];

  function nextTip(){ const t = S.data.tips; S.tip = (S.tip + 1) % t.length; return t[S.tip]; }
  function nextQuote(){ const q = S.data.quotes; S.quote = (S.quote + 1) % q.length; return q[S.quote]; }

  function open(show){
    root.classList.toggle('open', show); pop.setAttribute('aria-hidden', show ? 'false' : 'true');
    launcher.setAttribute('aria-expanded', show ? 'true' : 'false');
    launcher.setAttribute('aria-label', show ? 'Hide Pip the plant pal' : 'Open Pip the plant pal');
    try { P.sessionStorage.setItem('pip-open', show ? '1' : '0'); } catch (e) {}
    if (show) {
      root.classList.remove('nudge');
      if (!S.greeted) { S.greeted = true; say(null, 'Hi ' + S.data.username + '! 👋', S.data.greeting); setFx('happy', 1600); animate(body, 'jump');
        const r = body.getBoundingClientRect(); particles(r.left + r.width / 2, r.top + 30, ['👋','💚','✨'], 7); }
      else { say(null, S.data.label + ' ' + S.data.emoji, S.data.comment); }
    }
  }
  launcher.addEventListener('click', e => { ripple(e.clientX, e.clientY); open(!root.classList.contains('open')); });

  function react(el, bubbleEl, e){
    const now = Date.now(); S.clicks = S.clicks.filter(t => now - t < 1800); S.clicks.push(now);
    const x = e && e.clientX ? e.clientX : el.getBoundingClientRect().left + 80, y = e && e.clientY ? e.clientY : el.getBoundingClientRect().top + 60;
    ripple(x, y);
    if (S.clicks.length >= 5) { S.clicks = []; setFx('dizzy', 2600); animate(el, 'spin'); say(bubbleEl, 'Whoa…', 'Too many taps! My leaves are spinning 😵‍💫 Slow and steady grows the garden.'); particles(x, y, ['💫','⭐'], 6); return; }
    const moves = bad() ? ['shake','wiggle'] : ['jump','spin','wiggle','squish'];
    animate(el, moves[Math.floor(Math.random() * moves.length)]);
    if (bad()) setFx(null); else setFx('happy', 900);
    say(bubbleEl, '💡 Eco tip', nextTip()); particles(x, y, heartsFor(), 5);
  }
  function hide(el, bubbleEl){
    setFx('shell', 1800); say(bubbleEl, 'Eep!', 'Hiding behind my gloves… 🙈');
    setTimeout(()=>{ setFx('surprised', 900); say(bubbleEl, 'Peekaboo!', 'Okay, I’m back. Tap me for another tip!'); }, 1850);
  }
  function wire(el, bubbleEl){
    let press = 0, stroke = 0, lastX = 0, lastY = 0, lastTap = 0, hugged = false;
    el.addEventListener('click', e => { const now = Date.now(); if (hugged) { hugged = false; return; }
      if (now - lastTap < 300) { lastTap = 0; hide(el, bubbleEl); return; } lastTap = now; react(el, bubbleEl, e); });
    el.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); react(el, bubbleEl); } });
    el.addEventListener('pointerdown', e => { clearTimeout(press); press = setTimeout(()=>{ hugged = true; setFx('love', 2200); animate(el, 'squish');
      say(bubbleEl, 'Big hug!', 'Thank you for caring about our planet 💚'); particles(e.clientX, e.clientY, ['💚','💖','🫶'], 8); }, 650); });
    ['pointerup','pointerleave','pointercancel'].forEach(ev => el.addEventListener(ev, ()=>clearTimeout(press)));
    el.addEventListener('pointermove', e => {
      const r = el.getBoundingClientRect(); const rx = (e.clientY - r.top) / r.height - .5, ry = (e.clientX - r.left) / r.width - .5;
      const s = el.querySelector('svg.pip'); if (s && !reduce) s.style.transform = `rotateX(${-rx * 16}deg) rotateY(${ry * 22}deg)`;
      stroke += Math.hypot(e.clientX - lastX, e.clientY - lastY); lastX = e.clientX; lastY = e.clientY;
      if (stroke > 900 && S.fx !== 'love' && S.fx !== 'shell') { stroke = 0; setFx('love', 2000); say(bubbleEl, 'Hehe!', 'Hehe, that tickles my leaves! 🥰'); particles(e.clientX, e.clientY, ['💚','💕'], 5); }
    });
    el.addEventListener('pointerleave', ()=>{ stroke = 0; const s = el.querySelector('svg.pip'); if (s) s.style.transform = ''; });
  }
  wire(body, bubble); wire(art, ovBubble);

  root.querySelector('.pip-actions').addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return; const act = b.dataset.act;
    const r = body.getBoundingClientRect();
    if (act === 'close') open(false);
    if (act === 'tip') { say(null, '💡 Eco tip', nextTip()); animate(body, 'jump'); setFx(bad() ? null : 'happy', 900); }
    if (act === 'quote') { say(null, '✨ A little encouragement', nextQuote()); animate(body, 'wiggle'); particles(r.left + r.width / 2, r.top + 30, ['✨','🌟'], 5); }
    if (act === 'pet') { setFx('love', 2200); animate(body, 'squish'); say(null, 'A pat on the pot!', 'But I love the attention 💚');
      particles(r.left + r.width / 2, r.top + 40, ['💚','💖','✨'], 8); }
  });

  /* eyes follow the pointer; idle → sleepy, movement → wake up */
  let mx = 0, my = 0, queued = false;
  function track(){ queued = false; svgs().forEach(s => { const r = s.getBoundingClientRect(); if (!r.width) return;
      const cx = r.left + r.width / 2, cy = r.top + r.height * .6;
      s.style.setProperty('--px', Math.max(-1, Math.min(1, (mx - cx) / (r.width * 1.4))).toFixed(3));
      s.style.setProperty('--py', Math.max(-1, Math.min(1, (my - cy) / (r.height * 1.4))).toFixed(3)); }); }
  D.addEventListener('pointermove', e => { mx = e.clientX; my = e.clientY; if (!queued) { queued = true; P.requestAnimationFrame(track); }
    if (S.fx === 'sleepy') { setFx('surprised', 900); if (root.classList.contains('open')) say(null, 'Huh? Oh!', 'I must have dozed off in the sun. Welcome back! 🌱'); }
    S.idle = Date.now(); }, {passive:true});
  S.idle = Date.now();
  P.setInterval(()=>{ if (!S.fx && Date.now() - S.idle > 25000 && !reduce) setFx('sleepy'); }, 3000);

  /* in-page Insights stage: clicks give tips in its own bubble */
  D.addEventListener('click', e => { const box = e.target.closest && e.target.closest('.pip-stagebox'); if (!box || !S.data) return;
    const b = box.querySelector('.pip-inline-bubble'); if (!b) return; b.textContent = '💡 ' + nextTip(); b.classList.add('show');
    animate(box, bad() ? 'shake' : 'jump'); ripple(e.clientX, e.clientY); particles(e.clientX, e.clientY, heartsFor(), 5);
    clearTimeout(b._t); b._t = setTimeout(()=>b.classList.remove('show'), 5200); });

  /* centre-stage pop-up when the Insights tab opens */
  function showOverlay(){
    const d = S.data; if (!d) return;
    art.innerHTML = d.svg_center; overlay.querySelector('#pip-ov-title').textContent = d.emoji + ' Pip is ' + d.label.toLowerCase();
    overlay.querySelector('.sh-stage-name').textContent = 'Stage ' + d.stage.number + ' of 5 · ' + d.stage.emoji + ' ' + d.stage.label;
    say(ovBubble, 'Pip says', d.insight_comment);
    overlay.querySelector('.ov-mood').textContent = d.score + ' / 100';
    overlay.querySelector('.ov-pin').style.left = d.score + '%';
    overlay.querySelector('.ov-grow').textContent = d.stage.next_label ? (d.stage.to_next + ' growth pts to ' + d.stage.next_label) : 'Fully grown!';
    overlay.querySelector('.ov-growbar').style.width = Math.max(4, d.stage.progress * 100) + '%';
    if (root.classList.contains('open')) open(false);
    overlay.classList.add('show'); overlay.setAttribute('aria-hidden', 'false');
    if (S.fx) setFx(S.fx); const s = art.querySelector('svg.pip');
    if (s) { s.style.setProperty('--grow', '.35'); P.requestAnimationFrame(()=>P.requestAnimationFrame(()=>s.style.setProperty('--grow', d.stage.scale))); }
    setTimeout(()=>animate(art, bad() ? 'shake' : 'jump'), 700);
    overlay.querySelector('.pip-close').focus({preventScroll:true});
  }
  function hideOverlay(){ overlay.classList.remove('show'); overlay.setAttribute('aria-hidden', 'true'); }
  overlay.addEventListener('click', e => { if (e.target === overlay || e.target.closest('.pip-close')) hideOverlay(); });
  D.addEventListener('keydown', e => { if (e.key === 'Escape') { if (overlay.classList.contains('show')) hideOverlay(); else open(false); } });
  P.setInterval(()=>{
    const live = !!D.querySelector('.st-key-petloader');
    root.hidden = !live; if (!live) { hideOverlay(); return; }
    const t = D.querySelector('[role="tab"][aria-selected="true"]'); const name = t ? t.textContent : '';
    if (name.includes('Insights') && !S.lastTab.includes('Insights')) showOverlay();
    S.lastTab = name;
  }, 500);

  S.update = function(d){
    const prev = S.data; S.data = d;
    root.hidden = false; root.classList.toggle('pip-still', !d.motion); overlay.classList.toggle('pip-still', !d.motion);
    if (!prev || prev.svg_dock !== d.svg_dock) { body.innerHTML = d.svg_dock; if (S.fx) setFx(S.fx); }
    root.style.setProperty('--sh-mood', d.color); overlay.style.setProperty('--sh-mood', d.color);
    $('.pip-meter .val').textContent = d.emoji + ' ' + d.label + ' · ' + d.score + '/100';
    $('.pip-meter-bar i').style.width = Math.max(4, d.score) + '%';
    if (prev && prev.mood !== d.mood) {
      const worse = d.score < prev.score; open(true);
      say(null, worse ? 'Oh no… ' + d.emoji : 'Yay! ' + d.emoji, d.comment);
      animate(body, worse ? 'shake' : 'jump'); const r = body.getBoundingClientRect();
      particles(r.left + r.width / 2, r.top + 40, worse ? ['💨','💧','🌫️'] : ['💚','🌿','✨'], 7);
    }
    let wasOpen = '0'; try { wasOpen = P.sessionStorage.getItem('pip-open') || '0'; } catch (e) {}
    if (!prev && wasOpen === '1') { S.greeted = true; open(true); }
    if (!prev && wasOpen !== '1') { setTimeout(()=>{ if (!root.classList.contains('open')) { root.classList.add('nudge'); setTimeout(()=>root.classList.remove('nudge'), 6000); } }, 1800); }
  };
})();
""".replace("__ICON__", POT_ICON)

LOADER = """<script>
(function(){
  try { const fe = window.frameElement; if (fe) fe.style.cssText = 'position:fixed;width:0;height:0;border:0;opacity:0;pointer-events:none'; } catch (e) {}
  const P = window.parent, D = P.document;
  if (!P.__pip) { const s = D.createElement('script'); s.id = 'pip-core'; s.textContent = __CORE__; D.head.appendChild(s); }
  if (P.__pip && P.__pip.update) P.__pip.update(__DATA__);
})();
</script>"""


def _js(value):
    """Serialize a value for an inline script, keeping it from closing the tag early."""
    return json.dumps(value).replace("</", "<\\/")


def _article(word):
    """Choose 'a' or 'an' for the next stage name."""
    return "an" if word[:1].lower() in "aeiou" else "a"


def apply_css():
    """Add Pip's drawing and dock styles to the page."""
    st.markdown(PET_CSS, unsafe_allow_html=True)


def dock_payload(username, state, stage, tips, quotes, insight_state=None, motion=True):
    """Everything the corner dock and the Insights pop-up need, in one JSON-safe dict."""
    insight_state = insight_state or state
    greeting = (f"I'm {mascot.NAME}, your plant pal! Today I feel {state['label'].lower()} {state['emoji']}. "
                "Tap me for tips, tickle my leaves, hold me for a hug, or double-tap to see me hide!")
    insight_comment = (f"{insight_state['comment']} I'm {_article(stage['label'])} {stage['label'].lower()} right now — "
                       + (f"{stage['to_next']} more growth points and I'll become {_article(stage['next_label'])} {stage['next_label'].lower()}!"
                          if stage["next_label"] else "I'm fully grown, thanks to you!"))
    return {
        "username": username, "mood": state["mood"], "label": state["label"], "emoji": state["emoji"],
        "color": state["color"], "score": state["score"], "comment": state["comment"],
        "insight_comment": insight_comment, "greeting": greeting, "tips": list(tips), "quotes": list(quotes),
        "stage": {k: stage[k] for k in ("number", "key", "label", "emoji", "scale", "progress", "to_next", "next_label")},
        "svg_dock": pet_svg("pd", state["mood"], stage, min_scale=0.9),
        "svg_center": pet_svg("pc", insight_state["mood"], stage),
        "motion": bool(motion),
    }


def render_dock(payload):
    """Inject (once) and refresh the bottom-corner pet; hidden helper frame keeps no timers."""
    script = LOADER.replace("__CORE__", _js(PET_CORE)).replace("__DATA__", _js(payload))
    with st.container(key="petloader", height=1, border=False):
        components.html(script, height=0)
    st.markdown("<style>.st-key-petloader{position:absolute!important;width:0;height:0;overflow:hidden;opacity:0;pointer-events:none}</style>",
                unsafe_allow_html=True)


def insights_stage(state, stage):
    """Centre-stage Pip for the Insights tab: growth stage, comment, mood bar and growth bar."""
    path = []
    for index, (_, key, label, emoji, _) in enumerate(mascot.STAGES):
        cls = "on" if index == stage["index"] else ("done" if index < stage["index"] else "")
        path.append(f'<span class="{cls}">{emoji} {escape(label)}</span>')
    grow_text = (f"{stage['to_next']} growth points to {escape(stage['next_label'])}" if stage["next_label"]
                 else "Fully grown and in full bloom")
    scale = " · ".join(escape(mascot.MOOD_LABELS[key]) for key in reversed(mascot.MOOD_KEYS))
    svg = pet_svg("pi", state["mood"], stage)
    return f"""<div class="pip-inline" data-mood="{state['mood']}">
<div class="pip-stagebox" title="Tap Pip for a tip">{svg}<div class="pip-inline-bubble" role="status" aria-live="polite"></div></div>
<div>
<p class="sh-kicker">{stage['emoji']} Stage {stage['number']} of {len(mascot.STAGES)} · {escape(stage['label'])}</p>
<h3>{mascot.NAME} is {escape(state['label'].lower())} {state['emoji']}</h3>
<p class="sh-comment">{escape(state['comment'])}</p>
<div class="sh-meter-label"><span>Pet mood bar</span><span>{state['score']:.0f} / 100 · {escape(state['label'])}</span></div>
<div class="sh-moodbar" role="meter" aria-valuemin="0" aria-valuemax="100" aria-valuenow="{state['score']:.0f}" aria-label="Pip's mood: {escape(state['label'])}, {state['score']:.0f} out of 100"><i style="left:{state['score']:.1f}%">🪴</i></div>
<div class="sh-moodbar-scale" aria-hidden="true"><span>{scale.split(' · ')[0]}</span><span>{escape(mascot.MOOD_LABELS['calm'])}</span><span>{escape(mascot.MOOD_LABELS['thriving'])}</span></div>
<div class="sh-meter-label"><span>Growth</span><span>{stage['points']} pts · {grow_text}</span></div>
<div class="sh-growbar" role="img" aria-label="{stage['progress']:.0%} of the way to the next growth stage"><i style="width:{max(stage['progress'], 0.03) * 100:.1f}%"></i></div>
<div class="sh-stages">{''.join(path)}</div>
</div></div>"""
