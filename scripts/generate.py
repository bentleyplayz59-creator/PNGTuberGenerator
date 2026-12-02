import argparse
from pathlib import Path
import cairosvg

def render(opened):
    mouth = ('<path d="M445 610 Q512 650 579 610 Q574 691 512 696 Q450 691 445 610Z" fill="#54252b" stroke="#7b3a3d" stroke-width="8"/><path d="M460 625 Q512 641 564 625 Q550 654 512 656 Q474 654 460 625Z" fill="#f28d91"/>'
             if opened else '<path d="M457 633 Q512 660 567 633" fill="none" stroke="#8b4549" stroke-width="13" stroke-linecap="round"/><path d="M470 631 Q512 648 554 631" fill="none" stroke="#e7a0a0" stroke-width="5" stroke-linecap="round"/>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="0 0 1024 1024">
    <defs>
    <linearGradient id="skin" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#ffe0c4"/><stop offset=".5" stop-color="#f4bd99"/><stop offset="1" stop-color="#d98e73"/></linearGradient>
    <radialGradient id="light" cx=".36" cy=".22" r=".82"><stop stop-color="#fff0dc"/><stop offset=".7" stop-color="#f7c7a5" stop-opacity=".1"/><stop offset="1" stop-color="#a95d55" stop-opacity=".3"/></radialGradient>
    <linearGradient id="hair" x1=".15" y1="0" x2=".9" y2="1"><stop stop-color="#fff0a5"/><stop offset=".3" stop-color="#f4d36e"/><stop offset=".7" stop-color="#c99536"/><stop offset="1" stop-color="#946329"/></linearGradient>
    <linearGradient id="hood" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#496b88"/><stop offset=".5" stop-color="#263f5d"/><stop offset="1" stop-color="#14283f"/></linearGradient>
    <filter id="blur"><feGaussianBlur stdDeviation="14"/></filter></defs>
    <ellipse cx="512" cy="944" rx="300" ry="30" fill="#18283b" opacity=".18" filter="url(#blur)"/>
    <path d="M185 1024 Q202 835 310 790 Q383 756 512 756 Q641 756 714 790 Q822 835 839 1024Z" fill="url(#hood)" stroke="#172b42" stroke-width="12"/>
    <path d="M345 824 Q512 900 679 824 L739 1024 H285Z" fill="#7897ad" opacity=".5"/><path d="M410 790 Q512 855 614 790 L660 1024 H364Z" fill="#1b334e"/>
    <path d="M477 852 Q512 872 547 852 L566 1024 H458Z" fill="#9eb0bd" opacity=".75"/><path d="M512 878 V1024" stroke="#17283c" stroke-width="8" opacity=".6"/>
    <path d="M426 690 Q434 770 398 809 Q512 894 626 809 Q590 770 598 690Z" fill="url(#skin)"/>
    <ellipse cx="324" cy="493" rx="58" ry="91" fill="url(#skin)" stroke="#c47d68" stroke-width="7"/><ellipse cx="700" cy="493" rx="58" ry="91" fill="url(#skin)" stroke="#c47d68" stroke-width="7"/>
    <path d="M333 365 Q333 220 512 214 Q691 220 691 365 L675 545 Q660 682 512 735 Q364 682 349 545Z" fill="url(#skin)" stroke="#c47e69" stroke-width="8"/>
    <path d="M333 365 Q333 220 512 214 Q691 220 691 365 L675 545 Q660 682 512 735 Q364 682 349 545Z" fill="url(#light)"/>
    <ellipse cx="396" cy="567" rx="47" ry="22" fill="#e88782" opacity=".22" filter="url(#blur)"/><ellipse cx="628" cy="567" rx="47" ry="22" fill="#e88782" opacity=".22" filter="url(#blur)"/>
    <path d="M319 438 Q282 331 324 225 Q365 115 502 111 Q655 101 704 217 Q743 306 704 438 Q681 389 664 345 Q633 385 578 392 Q510 405 454 377 Q407 424 354 438Z" fill="url(#hair)" stroke="#a97932" stroke-width="10"/>
    <path d="M337 286 Q360 155 493 145 Q600 132 671 225 Q602 195 546 226 Q473 266 407 248 Q375 242 337 286Z" fill="#fff0a6" opacity=".72"/>
    <path d="M354 388 Q405 326 444 274 Q470 310 514 322 Q583 343 651 286 Q634 369 562 397 Q475 426 414 393Z" fill="url(#hair)" stroke="#bd8b3c" stroke-width="7"/>
    <path d="M389 250 Q420 177 501 160" fill="none" stroke="#fff4c0" stroke-width="18" opacity=".58" stroke-linecap="round"/><path d="M576 169 Q647 196 675 264" fill="none" stroke="#ffe99a" stroke-width="13" opacity=".55" stroke-linecap="round"/>
    <path d="M382 447 Q430 415 477 443 M547 443 Q594 415 642 447" fill="none" stroke="#8b632f" stroke-width="17" stroke-linecap="round"/>
    <path d="M378 492 Q426 453 480 491 Q432 535 378 492Z M544 491 Q598 453 646 492 Q592 535 544 491Z" fill="#fffaf2"/>
    <ellipse cx="433" cy="492" rx="20" ry="28" fill="#668b9a"/><ellipse cx="590" cy="492" rx="20" ry="28" fill="#668b9a"/><ellipse cx="433" cy="493" rx="10" ry="19" fill="#26394b"/><ellipse cx="590" cy="493" rx="10" ry="19" fill="#26394b"/>
    <circle cx="440" cy="482" r="7" fill="#fff"/><circle cx="597" cy="482" r="7" fill="#fff"/>
    <path d="M374 485 Q425 445 482 484 M540 484 Q597 445 650 485" fill="none" stroke="#79553d" stroke-width="8" stroke-linecap="round"/>
    <path d="M512 500 Q496 555 480 579 Q512 598 544 579" fill="none" stroke="#c78370" stroke-width="9" stroke-linecap="round" opacity=".7"/>
    {mouth}
    <path d="M380 621 Q398 672 448 691 M644 621 Q626 672 576 691" fill="none" stroke="#ffe4ca" stroke-width="12" opacity=".4" stroke-linecap="round"/>
    </svg>'''

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="output")
    out = Path(parser.parse_args().output)
    out.mkdir(parents=True, exist_ok=True)
    for filename, opened in (("mouth-closed.png", False), ("mouth-open.png", True)):
        cairosvg.svg2png(bytestring=render(opened).encode(), write_to=str(out / filename), output_width=1024, output_height=1024)
        print(f"Created {out / filename}")

if __name__ == "__main__":
    main()
