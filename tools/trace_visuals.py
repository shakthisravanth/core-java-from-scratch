"""Data-driven execution traces for the Java course.

SVG contains only local vector graphics and a synchronized CSS timeline.
The static final frame is also a complete, readable diagram. Positions use
the 900 x 242 work area; step actions describe changes, not drawing commands.
"""
import json
import re
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "tools/fundamentals_visuals.json"
W, H = 960, 672
OX, OY = 30, 202
FONT = "system-ui,-apple-system,BlinkMacSystemFont,Segoe UI,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Consolas,Menlo,monospace"
C = dict(bg="#0B1424", panel="#111E32", border="#283C56", text="#E8F0FA",
         dim="#9EB4CC", teal="#62E4DD", amber="#FFD28A", blue="#8EC5FF",
         green="#92E6AE", purple="#C6B5FF", red="#FCA5A5", result="#143336",
         code="#0D1A2D", console="#080F1B")
BEGIN = "<!-- course-visual:start -->"
END = "<!-- course-visual:end -->"
SECOND_BEGIN = "<!-- course-visual-example-2:start -->"
SECOND_END = "<!-- course-visual-example-2:end -->"


def t(x, y, value, size=20, color="text", weight=500, anchor="start", mono=False,
      available=None):
    value = str(value)
    if available is not None:
        size = min(size, max(10, int(available / (max(1, len(value)) * (.64 if mono else .60)))))
    return (f'<text x="{x:g}" y="{y:g}" font-family="{MONO if mono else FONT}" '
            f'font-size="{size}" font-weight="{weight}" fill="{C.get(color,color)}" '
            f'text-anchor="{anchor}">{escape(value)}</text>')


def rect(x, y, w, h, color="panel", stroke="border", r=9, sw=1):
    return (f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r}" '
            f'fill="{C.get(color,color)}" stroke="{C.get(stroke,stroke)}" stroke-width="{sw}"/>')


def line(x1, y1, x2, y2, color="border", sw=2, arrow=False):
    return (f'<path d="M{x1:g} {y1:g} L{x2:g} {y2:g}" fill="none" stroke="{C.get(color,color)}" '
            f'stroke-width="{sw}" stroke-linecap="round"'
            + (' marker-end="url(#arrow)"' if arrow else '') + '/>')


def geometry(item):
    return (OX + item["x"], OY + item["y"], item["w"], item["h"])


def center(item):
    x,y,w,h=geometry(item)
    return (x+w/2,y+h/2)


def endpoint(value, items):
    if isinstance(value, str):
        return center(items[value])
    return OX + value[0], OY + value[1]


def edge_path(edge, items):
    points=[endpoint(point,items) for point in edge]
    def boundary(origin,target,item):
        dx,dy=target[0]-origin[0],target[1]-origin[1]
        w,h=item["w"],item["h"]
        if item.get("kind")=="decision":
            scale=1/(abs(dx)/(w/2)+abs(dy)/(h/2)) if dx or dy else 0
        else:
            scale=min(w/2/abs(dx) if dx else float("inf"),
                      h/2/abs(dy) if dy else float("inf"))
        if dx or dy:
            length=(dx*dx+dy*dy)**.5
            return origin[0]+dx*scale+dx/length*2,origin[1]+dy*scale+dy/length*2
        return origin
    if isinstance(edge[0],str):
        points[0]=boundary(points[0],points[1],items[edge[0]])
    if isinstance(edge[-1],str):
        points[-1]=boundary(points[-1],points[-2],items[edge[-1]])
    path="M"+" L".join(f"{x:g} {y:g}" for x,y in points)
    return f'<path d="{path}" fill="none" stroke="#5B738E" stroke-opacity=".85" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" marker-end="url(#arrow)"/>'


def cell(item, value, active=False, hidden=False, value_class=None):
    if hidden:
        return ""
    x,y,w,h=geometry(item)
    kind=item.get("kind","box")
    color=item.get("tone","blue")
    stroke=color if active else "border"
    if kind=="label":
        return t(x,y+22,item["label"],18,color,650,available=w)
    if kind=="frame":
        return rect(x,y,w,h,"none",stroke,10,2) + t(x+12,y+22,item["label"],16,color,700,available=w-24)
    if kind=="decision":
        shape=(f'<path d="M{x+w/2:g} {y:g} L{x+w:g} {y+h/2:g} L{x+w/2:g} {y+h:g} '
               f'L{x:g} {y+h/2:g} Z" fill="{C["panel"]}" stroke="{C[stroke]}" stroke-width="{2.5 if active else 1.3}"/>')
        cap=t(x+w/2,y+h/2-6,item["label"],15,color,700,"middle",available=w*.65)
        val=t(x+w/2,y+h/2+18,value,18,"text",650,"middle",True,w*.65)
        if value_class:
            val=f'<g class="{value_class}">{val}</g>'
        return shape+cap+val
    if kind=="cell":
        # Index above an actual contiguous slot, with the stored value centered.
        shape=rect(x,y,w,h,"result" if active else "panel",stroke,6,2.2 if active else 1.2)
        label=t(x+w/2,y-8,item["label"],15,"dim",600,"middle",available=w)
        val=t(x+w/2,y+h/2+8,value,25,color if active else "text",650,"middle",True,w-12)
    else:
        shape=rect(x,y,w,h,"result" if active else "panel",stroke,10,2.2 if active else 1.2)
        if h<66:
            label=t(x+12,y+18,item["label"],12.5,color,650,available=w-24)
            val=t(x+w/2,y+h-11,value,19,"text",650,"middle",True,w-20)
        else:
            label=t(x+14,y+22,item["label"],15,color,650,available=w-28)
            val=t(x+w/2,y+h*0.64+6,value,23,"text",650,"middle",True,w-24)
    if value_class:
        val=f'<g class="{value_class}">{val}</g>'
    return shape+label+val


def track(scene, items, before, after, visible, step, i, timings, css, static=False):
    start, end, total = timings
    duration = end-start
    travel=min(1.05,duration*.43)
    phase_start=100*start/total
    phase_end=100*end/total
    landing=100*(start+travel)/total
    motion=step.get("move")
    motions=step.get("moves",[motion] if motion else [])
    pointer=step.get("pointer")
    outputs=[]
    # Canvas relationships and labels, with no false claim about physical JVM layout.
    for edge in step.get("edges",scene.get("edges",[])):
        outputs.append(edge_path(edge,items))
    destinations={m["to"]:j for j,m in enumerate(motions) if isinstance(m["to"],str)}
    settle={name:j for j,name in enumerate(step.get("settle",[])) if name not in destinations}
    # A shifted value leaves its old cell while the token is in motion.
    # Copying an unchanged value keeps the original visible; single-token Phase 1
    # assignments keep their original behavior.
    moving_sources={a["from"] for a in motions if isinstance(a["from"],str)
                    and before.get(a["from"])!=after.get(a["from"])} if len(motions)>1 else set()
    for name,item in items.items():
        if name not in visible:
            continue
        value=after.get(name,"")
        active=name in step.get("active",[])
        if not static and (name in destinations or name in settle) and before.get(name,"")!=value:
            suffix=(str(i) if motion else f"{i}_{destinations[name]}") if name in destinations else f"{i}_settle{settle[name]}"
            cls=f"arrive{suffix}"
            oldcls=f"previous{suffix}"
            outputs.append(cell(item,value,active,value_class=cls))
            # Show only the old value until the moving token reaches the slot.
            x,y,w,h=geometry(item)
            if item.get("kind")=="decision":
                old=t(x+w/2,y+h/2+18,before.get(name,""),18,"text",650,"middle",True,w*.65)
            elif item.get("kind")=="cell":
                old=t(x+w/2,y+h/2+8,before.get(name,""),25,"text",650,"middle",True,w-12)
            elif item["h"]<66:
                old=t(x+w/2,y+h-11,before.get(name,""),19,"text",650,"middle",True,w-20)
            else:
                old=t(x+w/2,y+h*0.64+6,before.get(name,""),23,"text",650,"middle",True,w-24)
            if name not in moving_sources:
                outputs.append(f'<g class="{oldcls}" opacity="0">{old}</g>')
            css.append(f'@keyframes {cls}{{0%,{landing:.6f}%{{opacity:0}} {landing+.0001:.6f}%,100%{{opacity:1}}}} .{cls}{{animation:{cls} {total:g}s step-end infinite}}')
            css.append(f'@keyframes {oldcls}{{0%{{opacity:1}} {landing:.6f}%,100%{{opacity:0}}}} .{oldcls}{{animation:{oldcls} {total:g}s step-end infinite}}')
        else:
            outputs.append(cell(item,value,active))
    for j,action in enumerate(motions if not static else []):
        a=endpoint(action["from"],items); b=endpoint(action["to"],items)
        dx,dy=b[0]-a[0],b[1]-a[1]
        value=str(action["text"])
        tw=max(56,min(300,24+len(value)*13))
        cls=f"move{i}" if motion else f"move{i}_{j}"
        token=rect(a[0]-tw/2,a[1]-19,tw,38,"result","teal",8,2)+t(a[0],a[1]+7,value,19,"teal",700,"middle",True,tw-14)
        outputs.append(f'<g class="{cls}" opacity="0">{token}</g>')
        # Briefly outline the destination when the transfer completes.
        if isinstance(action["to"], str):
            x, y, width, height = geometry(items[action["to"]])
            pulse = f"land{i}_{j}"
            outline = rect(x + 2, y + 2, width - 4, height - 4, "none", "teal", 7, 2)
            outputs.append(f'<g class="{pulse}" opacity="0">{outline}</g>')
            release = min(phase_end, landing + 100 * .55 / total)
            css.append(
                f'@keyframes {pulse}{{0%,{landing-.0001:.6f}%{{opacity:0}} '
                f'{landing:.6f}%{{opacity:1}} {release:.6f}%,100%{{opacity:0}}}} '
                f'.{pulse}{{animation:{pulse} {total:g}s ease-out infinite}}'
            )
        # A continuous translation, with a short fade after arrival.
        fade=min(phase_end-.0002,landing+100*.12/total)
        via=""
        if "via" in action:
            vx,vy=endpoint(action["via"],items)
            halfway=(phase_start+landing)/2
            via=f'{halfway:.6f}%{{opacity:1;transform:translate({vx-a[0]:g}px,{vy-a[1]:g}px)}} '
        css.append(f'@keyframes {cls}{{0%,{phase_start:.6f}%{{opacity:0;transform:translate(0px,0px)}} '
                   f'{phase_start+.0001:.6f}%{{opacity:1;transform:translate(0px,0px);animation-timing-function:cubic-bezier(.2,.72,.35,1)}} '
                   +via+
                   f'{landing:.6f}%{{opacity:1;transform:translate({dx:g}px,{dy:g}px)}} '
                   f'{fade:.6f}%,100%{{opacity:0;transform:translate({dx:g}px,{dy:g}px)}}}} '
                   f'.{cls}{{animation:{cls} {total:g}s linear infinite}}')
    if pointer:
        a=endpoint(pointer[0],items); b=endpoint(pointer[1],items)
        # Pointers in traversal run above the array, not over its values.
        offset=step.get("pointer_offset",-38)
        ax,ay=a[0],a[1]+offset; bx,by=b[0],b[1]+offset
        marker=f'<path d="M{bx:g} {by-10:g} l-8 -12 h16 z" fill="{C["amber"]}"/>'
        if static:
            outputs.append(marker)
        else:
            cls=f"cursor{i}"; dx,dy=ax-bx,ay-by
            outputs.append(f'<g class="{cls}">{marker}</g>')
            css.append(f'@keyframes {cls}{{0%,{phase_start:.6f}%{{transform:translate({dx:g}px,{dy:g}px)}} '
                       f'{landing:.6f}%,100%{{transform:translate(0px,0px)}}}} .{cls}{{animation:{cls} {total:g}s ease-in-out infinite}}')
    return "".join(outputs)


def code_text(step, source):
    if "command" in step:
        return "COMMAND",step["command"]
    code=step["code"]
    # Match exact source lines, including comments/strings, after indentation.
    matches=[i for i,line in enumerate(source,1) if line.strip()==code]
    if not matches:
        raise ValueError(f"Code statement not found in source: {code!r}")
    line=step.get("line",matches[0])
    if line not in matches:
        raise ValueError(f"Invalid explicit source line {line} for {code!r}")
    return "LINE "+str(line),code


def console_window(step, previous):
    """Keep the full recorded stdout in the player and show the last lines here."""
    if "stdout" in step:
        output = step["stdout"]
        return (output.splitlines() if isinstance(output, str) else output)[-5:]
    output = step.get("console", previous)
    return [output] if isinstance(output, str) else output


def render(scene, chapter, seconds):
    items={item["id"]:item for item in scene["items"]}
    if len(items)!=len(scene["items"]):
        raise ValueError(f"Duplicate item ID: {scene['title']}")
    for item in items.values():
        x,y,w,h=item["x"],item["y"],item["w"],item["h"]
        if min(x,y,w,h)<0 or x+w>900 or y+h>242:
            raise ValueError(f"Item outside work area: {item}")
    source_dir=ROOT/"chapters"/chapter/"examples"
    source=(source_dir/scene["source"]).read_text().splitlines()
    steps=scene["steps"]
    if not steps: raise ValueError("Empty trace")
    times=[float(step.get("seconds",seconds)) for step in steps]
    if any(not 1.5<=s<=8 for s in times):
        raise ValueError("Step duration must be 1.5–8 seconds")
    # Keep the work area fixed while sizing the console for each program.
    rows = max(1, *(len(console_window(step, [])) for step in steps))
    trim = min(62, (5 - rows) * 21)
    height = H - trim
    times[-1]+=2.5
    total=sum(times)
    css=[]; frames=[]
    values={name:item.get("value","") for name,item in items.items()}
    visible={name for name,item in items.items() if not item.get("hidden")}
    console=[]; elapsed=0
    edges=scene.get("edges",[])
    for i,(step,dur) in enumerate(zip(steps,times)):
        edges=step.get("edges",edges)
        if "edges" in step or edges!=scene.get("edges",[]):
            step={**step,"edges":edges}
        before=values.copy()
        values.update(step.get("set",{}))
        visible.update(step.get("show",[])); visible.difference_update(step.get("hide",[]))
        if not (set(values) | visible) <= set(items):
            raise ValueError("Unknown item ID")
        if not set(step.get("active",[]))<=set(items):
            raise ValueError("Unknown active item")
        old_console=console
        console=console_window(step, console)
        if len(console)>5: raise ValueError("Console supports five recent lines")
        if step.get("source_file"):
            other=source_dir/step["source_file"]
            if not other.resolve().is_relative_to(source_dir.resolve()):
                raise ValueError("Source file must stay in the chapter examples directory")
            label,code=code_text(step,other.read_text().splitlines())
            label=other.name+" · "+label
        else:
            label,code=code_text(step,source)
        a,b=100*elapsed/total,100*(elapsed+dur)/total
        cls=f"frame{i}"
        # One visible frame at a time; absolute shared clock keeps code and
        # motion synchronized. Last frame stays visible if CSS is unavailable.
        timing=f"0%{{opacity:{int(i==0)}}}"
        if i>0: timing+=f" {a:.6f}%{{opacity:1}}"
        if i<len(steps)-1: timing+=f" {b:.6f}%,100%{{opacity:0}}"
        else: timing+=" 100%{opacity:1}"
        css.append(f'@keyframes {cls}{{{timing}}} .{cls}{{animation:{cls} {total:g}s step-end infinite}}')
        content=[
            rect(30,92,900,84,"code","border",11),
            rect(856,102,62,22,"panel","border",6),
            t(48,117,label,13.5,"blue",700),
            t(48,152,code,22,"teal",650,mono=True,available=856),
            t(887,117,f"{i+1:02d} / {len(steps):02d}",12.5,"dim",650,"middle",True),
            line(30,449,930,449,"border",1.2),
            t(30,474,"CONSOLE · latest lines",13,"dim",700),
            rect(30,484,900,126-trim,"console","border",10),
        ]
        def terminal(lines):
            return "".join(t(48,508+21*j,s,17,"green" if lines else "dim",500,mono=True,available=858)
                           for j,s in enumerate(lines or ["—"]))
        if console != old_console and (step.get("move") or step.get("moves")):
            landing=100*(elapsed+min(1.05,dur*.43))/total
            new,old=f"outnew{i}",f"outold{i}"
            content.append(f'<g class="{new}">{terminal(console)}</g>')
            content.append(f'<g class="{old}" opacity="0">{terminal(old_console)}</g>')
            css.append(f'@keyframes {new}{{0%{{opacity:0}} {landing:.6f}%,100%{{opacity:1}}}} .{new}{{animation:{new} {total:g}s step-end infinite}}')
            css.append(f'@keyframes {old}{{0%{{opacity:1}} {landing:.6f}%,100%{{opacity:0}}}} .{old}{{animation:{old} {total:g}s step-end infinite}}')
        else:
            content.append(terminal(console))
        content.append(rect(30,620-trim,900,38,"result","border",9,1))
        content.append(t(46,644-trim,step["say"],16.5,"text",550,available=864))
        content.append(track(scene,items,before,values,visible,step,i,(elapsed,elapsed+dur,total),css))
        frames.append(f'<g class="{cls}" opacity="{int(i==len(steps)-1)}">{"".join(content)}</g>')
        elapsed+=dur
    # Reduced-motion users get the final, fully populated state with no moving tokens.
    css.append('@media (prefers-reduced-motion: reduce) { g {animation:none!important} }')
    desc=scene["caption"]+" "+" ".join(s["say"] for s in steps)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="{height}" viewBox="0 0 960 {height}" role="img" aria-labelledby="title desc">\n'
            f'<title id="title">{escape(scene["title"])}</title><desc id="desc">{escape(desc)}</desc>\n'
            '<defs><marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 1 L8 5 L0 9Z" fill="#5B738E"/></marker><style>\n'
            +"\n".join(css)+"\n</style></defs>\n"+
            rect(1,1,W-2,height-2,"bg","border",16,1.4)+
            t(30,38,scene["title"],29,"text",750,available=900)+
            t(30,66,scene["subtitle"],17.5,"dim",450,available=900)+
            "\n"+"\n".join(frames)+'\n</svg>\n')


def readable(text):
    return re.sub(r"(\w+<[A-Za-z, ]+>)", r"`\1`", text)


def block(scene, filename, begin, end):
    transcript = "\n".join(
        f"{number}. {readable(step['say'])}" for number, step in enumerate(scene["steps"], 1)
    )
    return f"""{begin}
**Predict before watching.** {scene['question']}

[**Play {scene['source']} interactively**](https://shakthisravanth.github.io/core-java-from-scratch/player.html#{scene['source'][:-5]})

<details>
<summary>Watch the repeating diagram</summary>

![{scene['caption']}](../../assets/diagrams/{filename})

{readable(scene['caption'])}

</details>

<details>
<summary>Read the execution one step at a time</summary>

{transcript}

</details>
{end}"""


def replace_block(readme, begin, end, new, insert_at=None):
    if begin in readme or end in readme:
        result,n=re.subn(re.escape(begin)+r".*?"+re.escape(end),lambda _:new,readme,flags=re.S)
        if n!=1: raise ValueError(f"Invalid marker pair: {begin}")
        return result
    if insert_at is None: raise ValueError(f"Missing marker: {begin}")
    return readme[:insert_at]+new+"\n\n"+readme[insert_at:]


def load(path=CONFIG):
    data=json.loads(path.read_text(encoding="utf-8"))
    for name,color in data.get("theme",{}).items():
        if name not in C or not re.fullmatch(r"#[0-9a-fA-F]{6}",color):
            raise ValueError(f"Invalid theme color {name}: {color}")
        C[name]=color
    return data


def outputs_for(chapter, scenes, seconds, readme_path):
    if len(scenes)!=2: raise ValueError("Expected two traces per chapter")
    readme=readme_path.read_text(encoding="utf-8")
    outputs={}
    for i,scene in enumerate(scenes):
        filename=chapter+("-example-2" if i else "")+".svg"
        outputs[ROOT/"assets"/"diagrams"/filename]=render(scene,chapter,seconds)
        if i==0:
            readme=replace_block(readme,BEGIN,END,block(scene,filename,BEGIN,END))
        else:
            readme=replace_block(readme,SECOND_BEGIN,SECOND_END,
                                 block(scene,filename,SECOND_BEGIN,SECOND_END))
    outputs[readme_path]=readme
    return outputs
