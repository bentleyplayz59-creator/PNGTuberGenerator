from pathlib import Path
import cairosvg

OUT = Path('output')
OUT.mkdir(exist_ok=True)

SVG = r'''<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512">
<defs>
 <linearGradient id="skin" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#ffe0c4"/><stop offset=".55" stop-color="#e8b895"/><stop offset="1" stop-color="#bd876e"/></linearGradient>
 <linearGradient id="hair" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#ffe08a"/><stop offset=".5" stop-color="#d9a642"/><stop offset="1" stop-color="#9b682b"/></linearGradient>
 <linearGradient id="jacket" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#33314d"/><stop offset=".5" stop-color="#17172c"/><stop offset="1" stop-color="#090d1d"/></linearGradient>
 <linearGradient id="denim" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#6b91b8"/><stop offset="1" stop-color="#294d75"/></linearGradient>
 <linearGradient id="shirt" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#48405f"/><stop offset="1" stop-color="#25213c"/></linearGradient>
 <filter id="shadow" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="5"/></filter>
</defs>
<!-- soft ground shadow --> <ellipse cx="256" cy="486" rx="125" ry="13" fill="#101827" opacity=".18" filter="url(#shadow)"/>
<!-- legs -->
<path d="M190 376 L255 378 L249 484 Q225 494 198 485 L181 399Z" fill="url(#denim)" stroke="#203d60" stroke-width="3"/>
<path d="M258 378 L322 376 L331 400 L313 485 Q285 494 261 484 L253 405Z" fill="url(#denim)" stroke="#203d60" stroke-width="3"/>
<path d="M224 389 L220 480 M286 389 L291 480" stroke="#a9c4df" stroke-width="2" opacity=".35"/>
<path d="M195 480 Q221 490 249 481 L251 497 Q222 507 189 498Z M263 481 Q294 490 325 480 L331 498 Q297 507 258 497Z" fill="#20243a"/>
<path d="M184 494 Q216 501 252 493 L260 507 L180 507Z M258 493 Q296 501 333 493 L340 507 L254 507Z" fill="#e8e8ef" stroke="#3c4056" stroke-width="3"/>
<path d="M183 504 L258 504 M256 504 L338 504" stroke="#9b4de2" stroke-width="3"/>
<!-- neck --> <path d="M225 184 L287 184 L291 238 Q256 260 221 238Z" fill="url(#skin)"/>
<!-- arms behind jacket -->
<path d="M184 226 Q160 226 145 247 L105 305 Q95 321 108 331 Q121 338 132 322 L180 278 L211 266Z" fill="url(#skin)" stroke="#9c6c59" stroke-width="2"/>
<path d="M328 226 Q352 226 367 247 L407 305 Q417 321 404 331 Q391 338 380 322 L332 278 L301 266Z" fill="url(#skin)" stroke="#9c6c59" stroke-width="2"/>
<!-- hands and fingers -->
<path d="M108 319 Q97 326 89 339 L79 355 Q76 362 82 364 Q87 365 92 357 L101 347 L94 365 Q92 372 98 373 Q104 373 107 364 L116 347 L112 365 Q112 372 118 371 Q124 370 124 361 L128 343 L133 332Z" fill="url(#skin)" stroke="#9c6c59" stroke-width="1.5"/>
<path d="M404 319 Q415 326 423 339 L433 355 Q436 362 430 364 Q425 365 420 357 L411 347 L418 365 Q420 372 414 373 Q408 373 405 364 L396 347 L400 365 Q400 372 394 371 Q388 370 388 361 L384 343 L379 332Z" fill="url(#skin)" stroke="#9c6c59" stroke-width="1.5"/>
<!-- shirt torso --> <path d="M197 218 Q224 205 256 208 Q288 205 315 218 L339 377 Q302 395 256 393 Q210 395 173 377Z" fill="url(#shirt)" stroke="#0e1020" stroke-width="4"/>
<!-- tee print --> <path d="M218 265 Q256 245 294 265 L300 321 Q256 339 212 321Z" fill="#554c70" opacity=".8"/><path d="M224 276 L288 309 M288 276 L224 309" stroke="#b18bd7" stroke-width="5" opacity=".75"/><circle cx="256" cy="292" r="10" fill="#e8c66d"/>
<!-- jacket body and lapels --> <path d="M192 216 Q210 202 231 205 L256 224 L281 205 Q302 202 320 216 L344 365 Q315 382 286 378 L278 255 L256 278 L234 255 L226 378 Q197 382 168 365Z" fill="url(#jacket)" stroke="#090b18" stroke-width="5"/>
<path d="M192 216 L229 208 L256 224 L232 281 L211 256 L226 376 L173 365Z" fill="#28263f" stroke="#a84cff" stroke-width="4"/>
<path d="M320 216 L283 208 L256 224 L280 281 L301 256 L286 376 L339 365Z" fill="#222039" stroke="#a84cff" stroke-width="4"/>
<path d="M229 209 L256 224 L283 209 L272 249 L256 266 L240 249Z" fill="#17182b" stroke="#d6b15b" stroke-width="2"/>
<path d="M178 337 L224 347 M288 347 L334 337" stroke="#b64cff" stroke-width="4"/>
<!-- jacket sleeves --> <path d="M195 220 Q174 216 159 237 L126 293 L151 311 L193 265 L215 246Z" fill="url(#jacket)" stroke="#111323" stroke-width="4"/><path d="M317 220 Q338 216 353 237 L386 293 L361 311 L319 265 L297 246Z" fill="url(#jacket)" stroke="#111323" stroke-width="4"/>
<path d="M126 293 L151 311 M386 293 L361 311" stroke="#b54cff" stroke-width="5"/>
<!-- chain --> <path d="M226 220 Q256 265 286 220" fill="none" stroke="#f4cf72" stroke-width="6" stroke-linecap="round"/><path d="M230 224 Q256 263 282 224" fill="none" stroke="#fff0b3" stroke-width="2"/><path d="M256 253 L263 263 L256 273 L249 263Z" fill="#f1c65e" stroke="#9a6b25" stroke-width="2"/>
<|!-- head silhouette --> <path d="M194 89 Q198 48 256 46 Q314 48 318 89 L311 157 Q305 206 256 211 Q207 206 201 157Z" fill="url(#skin)" stroke="#986b58" stroke-width="2"/>
<!-- ears --> <ellipse cx="195" cy="133" rx="13" ry="22" fill="#d9a88d"/><ellipse cx="317" cy="133" rx="13" ry="22" fill="#d9a88d"/>
<!-- braids cap --> <path d="M193 112 Q180 48 256 42 Q332 48 319 112 Q304 76 284 69 Q256 54 228 69 Q207 78 193 112Z" fill="url(#hair)" stroke="#a97731" stroke-width="3"/>
<!-- long individual braids -->
<g stroke="#986526" stroke-width="2"><path d="M199 82 Q183 127 195 171 Q188 202 201 230" fill="none"/><path d="M210 68 Q195 117 207 165 Q200 200 214 231" fill="none"/><path d="M222 59 Q211 111 220 161 Q214 201 228 234" fill="none"/><path d="M290 59 Q301 111 292 161 Q298 201 284 234" fill="none"/><path d="M302 68 Q317 117 305 165 Q312 200 298 231" fill="none"/><path d="M313 82 Q329 127 317 171 Q324 202 311 230" fill="none"/></g>
<g fill="none" stroke="#ffe6a0" stroke-width="3" opacity=".8"><path d="M199 88 Q190 128 201 169 Q194 202 207 224"/><path d="M215 71 Q204 117 214 162 Q208 198 220 226"/><path d="M297 71 Q308 117 298 162 Q304 198 292 226"/><path d="M313 88 Q322 128 311 169 Q318 202 305 224"/></g>
<!-- headphones --> <path d="M184 139 Q175 48 256 43 Q337 48 328 139" fill="none" stroke="#242238" stroke-width="13"/><rect x="177" y="119" width="24" height="49" rx="10" fill="#25243b" stroke="#b54cff" stroke-width="3"/><rect x="311" y="119" width="24" height="49" rx="10" fill="#25243b" stroke="#b54cff" stroke-width="3"/>
<!-- face details -->
<path d="M218 120 Q234 111 246 119 M266 119 Q280 111 294 120" fill="none" stroke="#765044" stroke-width="4" stroke-linecap="round"/>
<path d="M218 134 Q232 125 246 134 Q233 144 218 134Z M266 134 Q280 125 294 134 Q280 144 266 134Z" fill="#fffdf8" stroke="#8b685b" stroke-width="1.5"/>
<ellipse cx="232" cy="134" rx="6" ry="8" fill="#8dc7ed"/><ellipse cx="280" cy="134" rx="6" ry="8" fill="#8dc7ed"/><circle cx="232" cy="134" r="3" fill="#263c56"/><circle cx="280" cy="134" r="3" fill="#263c56"/><circle cx="234" cy="131" r="2" fill="white"/><circle cx="282" cy="131" r="2" fill="white"/>
<path d="M256 137 Q250 153 248 160 Q256 166 264 160" fill="none" stroke="#b47f6b" stroke-width="3" stroke-linecap="round"/>
<!-- beard --> <path d="M211 160 Q218 178 232 180 Q244 191 256 184 Q268 191 280 180 Q294 178 301 160 Q299 196 278 204 Q256 215 234 204 Q213 196 211 160Z" fill="#b67d48" opacity=".95"/><path d="M220 174 Q239 184 256 179 Q273 184 292 174" fill="none" stroke="#e0aa6d" stroke-width="3"/>
<!-- mouth expression --> MOUTH
</svg>'''

for opened in (False, True):
    mouth = ('<path d="M239 171 Q256 166 273 171 Q271 188 256 190 Q241 188 239 171Z" fill="#5c2630" stroke="#733e43" stroke-width="2"/><path d="M244 173 Q256 170 268 173 Q256 178 244 173Z" fill="#fff1e7"/>' if opened else '<path d="M240 174 Q256 180 272 174" fill="none" stroke="#713e3e" stroke-width="3.5" stroke-linecap="round"/>')
    path = OUT / ('mouth-open.svg' if opened else 'mouth-closed.svg')
    path.write_text(SVG.replace('MOUTH', mouth), encoding='utf-8')
    png = OUT / ('mouth-open.png' if opened else 'mouth-closed.png')
    cairosvg.svg2png(url=str(path), write_to=str(png), output_width=512, output_height=512)
    path.unlink()
print('Rendered detailed custom PNGTuber avatar in two mouth states.')
