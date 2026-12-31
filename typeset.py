"""Write the manuscript in LaTeX from this directory. Python 3.10+."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
HEADER = r"""\documentclass[a4paper,11pt]{article}
\usepackage[top=23mm,bottom=22mm,left=21.5mm,right=21.5mm,headheight=16pt,headsep=9mm,footskip=12mm]{geometry}
\usepackage[cmex10]{amsmath}
\usepackage{amssymb,booktabs,xcolor,graphicx,fancyhdr,hyperref}
\definecolor{ink}{HTML}{152E47}
\definecolor{slate}{HTML}{445A70}
\definecolor{forest}{HTML}{006851}
\definecolor{rulegray}{HTML}{BDCDCF}
\hypersetup{colorlinks=true,urlcolor=forest,linkcolor=forest,citecolor=forest,
 pdfauthor={elcontemplador},pdftitle={Erdos 609 - Limits on good-box expansions},
 pdfsubject={Research draft on Erdos problem 609},
 pdfdisplaydoctitle=true,bookmarksopen=true}
\urlstyle{same}
\raggedbottom
\setlength{\parskip}{3.3pt plus 1pt minus 1pt}
\linespread{0.965}
\setlength{\parindent}{0pt}
\setlength{\emergencystretch}{2.3em}
\clubpenalty=10000 \widowpenalty=10000 \displaywidowpenalty=10000
\setlength{\topsep}{3pt}
\setlength{\itemsep}{1pt}
\setlength{\abovedisplayskip}{6pt plus 1pt minus 2pt}
\setlength{\belowdisplayskip}{6pt plus 1pt minus 2pt}
\setlength{\textfloatsep}{12pt}
\setlength{\intextsep}{10pt}
\renewcommand{\labelitemi}{\textcolor{forest}{\raisebox{.18ex}{\scriptsize$\bullet$}}}
\pagestyle{fancy}\fancyhf{}
\lhead{\sffamily\small\color{ink}\bfseries Ramsey theory \space / \space Erd\H os 609}
\rhead{\sffamily\small\color{slate}Good-box expansions}
\renewcommand{\headrulewidth}{0.35pt}
\lfoot{\small\sffamily\color{slate}elcontemplador\qquad 31 December 2026}
\rfoot{\sffamily\large\bfseries\color{ink}\thepage}
\makeatletter
\renewcommand{\section}{\@startsection{section}{1}{0pt}{-2.0ex plus -.4ex minus -.2ex}{.55ex plus .1ex}{\color{ink}\sffamily\bfseries\large}}
\renewcommand{\subsection}{\@startsection{subsection}{2}{0pt}{-1.6ex plus -.4ex minus -.2ex}{.38ex plus .1ex}{\color{forest}\sffamily\bfseries\normalsize}}
\makeatother
\begin{document}
\color{ink}
\thispagestyle{empty}
\pdfbookmark[0]{Limits on good-box expansions}{top}
{\small\bfseries\sffamily\color{forest} RAMSEY THEORY \quad / \quad ERD\H OS 609 \hfill 31 DECEMBER 2026}\par\vspace{8pt}
{\LARGE\bfseries Limits on good-box expansions\par}\vspace{6pt}
{\large\bfseries elcontemplador} \quad {\sffamily\color{slate} with OpenAI Codex (GPT-6)}\par\vspace{6pt}
{\color{rulegray}\hrule height .7pt}\vspace{5pt}"""



REVIEW = r"""
\vspace{7pt}
\textcolor{forest}{\bfseries\sffamily PARTIAL RESULT}\qquad
\href{https://erdosproblemaday.com/problem/609}{Erd\H os problem 609}\par
How efficiently can we build colourings without short monochromatic odd cycles?
In the good-box method a single step replaces a side of parameter $n$ by $m$ new sides. We prove that for any fixed $\delta>0$, increasing \emph{every} side parameter by at least the factor $1+\delta$ requires
\[
  \boxed{\quad m=\Omega_\delta(n^{1/3}).\quad}
\]
This is a necessary cost for an arbitrary single-coordinate expansion, including those with nonlinear labels. It does not impose a restriction on general colourings.\par
\subsection*{Three comparisons}
\begin{center}
\setlength{\tabcolsep}{6pt}\renewcommand{\arraystretch}{1.35}
\begin{tabular}{@{}lll@{}}
 \toprule
 \textsf{Quantity} & \textsf{Previous bound} & \textsf{Here}\\
 \midrule
 Outputs for fixed proportional gain & $\Omega(\log n)$ & $\Omega_\delta(n^{1/3})$\\
 Gain at fixed arity, general case & $O_m(\sqrt n)$ & $O_m(\log(2n))$\\
 Arity cap preserving leading exponent & $o(\log N)$ & $N^{o(1)}$\\
 \bottomrule
\end{tabular}\end{center}
The last comparison concerns repeated expansions from one side of parameter 1. If all final sides have parameter at least $N$ and the arity cap is $N^{o(1)}$, the logarithm to base 2 of the final dimension is at least $(1/2-o(1))(\log_2 N)^2$, matching the classical leading coefficient.\par
\subsection*{Why the cost accumulates slowly}
Follow a point through alternate layers. We initially select it with room to move each cut. If an active coordinate is too expensive, a new choice of cuts forces a change of parity in an active coordinate. That coordinate loses its entire positive score. The times when we can charge this loss to the same coordinate are geometrically separated.\par
\subsection*{A scale to keep in mind}
Suppose every step is allowed up to $(\log N)^{10}$ outputs. Even with this growing freedom the leading coefficient is still $1/2$. Allowing as many as $N^{1/6}$ outputs per step changes our guaranteed coefficient to $1/8$, which still rules out a polynomial final dimension under this arity cap.\par
\subsection*{What to check}
Section 3 turns failure of a selection into a good box. Section 4 revisits the first selection in at most two coordinates. Section 5 excludes charges to the terminal coordinate from its own bound. Section 6 gives the uniform estimate for expansion trees.\par
\vfill
{\small\color{slate}The main proofs use no computational input. The references and the restricted cases covered by earlier results appear in Section 2. Two optional programs check finite instances.}\par
"""

def inline(line):
    def link(m):
        label, target = m.groups()
        if target.endswith(".md") and not target.startswith("https://"):
            return label
        target = target.replace("%", r"\%").replace("~",r"\string~").replace("#",r"\#")
        return r'\href{' + target + '}{' + label + '}'
    line = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', link, line)
    line = re.sub(r'\*\*(.+?)\*\*', r'\\textbf{\1}', line)
    line = line.replace("Hölder",r'H\"older')
    line = line.replace("Fejér",r"Fej\'er")
    line = line.replace("Erdős", r"Erd\H{o}s").replace("§3", "Section 3")
    line = re.sub(r"§(\d+)", r"Section \1", line)
    line = re.sub(r"(?<!\*)\*([^*]+?)\*(?!\*)",r"\\emph{\1}",line)
    line = line.replace("–","--").replace("“","``").replace("”","''").replace("’","'")
    line = re.sub(r'`([^`]+)`', r'\\textsf{\1}', line)
    return line




def paper(file, part):
    rows = (ROOT/file).read_text(encoding="utf-8").splitlines()
    result = []
    mode = ""
    if rows[0].startswith("# "):
        rows = rows[2:]
    title = inline(rows[0][3:])
    result.append(r"\clearpage")
    result.append(r"\setlength{\parskip}{2.4pt plus .6pt minus 1pt}" if part in ("IV", "V") else r"\setlength{\parskip}{3.3pt plus 1pt minus 1pt}")
    if part=="IV":
        result.append(r"\linespread{0.937}\selectfont")
    else:
        result.append(r"\linespread{0.965}\normalsize\selectfont")
    result.append(r"\phantomsection\pdfbookmark[0]{"+title+"}{p"+part+r"}\section*{"+title+"}")
    current = []
    def flush():
        if current:
            result.append(inline(" ".join(current))+r"\par")
            current.clear()
    lines = iter(rows[1:])
    for row in lines:
        if row == "~~~sh":
            flush()
            result.append(r"\begin{quote}\sffamily\small")
            for command in lines:
                if command == "~~~":
                    break
                result.append(command+r"\par")
            result.append(r"\end{quote}")
            continue
        if row == "$$":
            if current:
                result.append(inline(" ".join(current)))
                current.clear()
            eqn = []
            for item in lines:
                if item == "$$":
                    break
                eqn.append(item)
            else:
                raise ValueError("unclosed formula")
            if part == "IV" and "e_1(v)" in eqn[0]:
                result.append("$"+" ".join(eqn).strip()+"$ ")
            else:
                result.append(r"\["+" ".join(eqn)+r"\]")
            continue
        if row.startswith("### "):
            flush()
            result.append(r"\subsection*{"+inline(row[4:])+"}")
            continue
        if row.startswith("## "):
            flush()
            title = inline(row[3:])
            result.append((r"\subsection*{" if part else r"\section*{")+title+"}")
            continue
        kind = ("itemize" if row.startswith("* ") else
                "enumerate" if re.match(r"\d+\. ", row) else "")
        if kind != mode:
            flush()
            if mode:
                result.append(r"\end{"+mode+"}")
            if kind:
                result.append(r"\begin{"+kind+"}")
            mode = kind
        if kind:
            result.append(r"\item "+inline(row.split(" ", 1)[1]))
        elif row:
            current.append(row)
        else:
            flush()
    flush()
    if mode:
        result.append(r"\end{"+mode+"}")
    return "\n".join(result)




def checks():
    note = (ROOT/"README.md").read_text(encoding="utf-8")
    return "\n".join([
        r"\clearpage\phantomsection\pdfbookmark[0]{Checks and credit}{checks}",
        r"\section*{Checks and credit}",
        r"\subsection*{A local obstruction}",
        r"Here is why one cannot simply order the active coordinates and demand cost two on each coordinate before the first change of parity. Use the three consecutive layers",
        r"\[\{(0,0),(2,1)\},\quad\{(1,2),(3,1)\},\quad\{(2,4),(4,3)\}.\]",
        r"The old point is $(0,0)$ and the centres are $-1/2$. Both coordinates are active. A common even translation moves everything into positive coordinates. Each neighbouring union is a full clique. The choice $(2,4)$ has no reset and exceeds cost two in the second coordinate. The choice $(4,3)$ resets the second coordinate but exceeds cost two in the first.\par",
        r"\subsection*{Independent finite search}",
        r"The optional enumeration in \textsf{bounded.py} finds the following sharp costs for the single transition of Lemma 4, using its scoring convention.\par",
        r"\begin{center}\renewcommand{\arraystretch}{1.22}\begin{tabular}{lccc}\toprule",
        r"Dimension & 1 & 2 & 3\\\midrule",
        r"Without reservation & 2 & 4 & 6\\",
        r"With reservation & 2 & 4 & 8\\\bottomrule\end{tabular}\end{center}",
        r"The script checks upper bounds by ruling out full cliques of failing rows after finite clipping. It tests six matching lower witnesses on actual triples of balanced layers. Details are in \textsf{LOCAL.md}. These are local costs only. The proof of the main theorems does not use this enumeration.\par",
        r"\subsection*{Reproduction}",
        r"Run with Python 3.10+ and the standard library only.\par",
        r"{\sffamily\small python3 -I -B cuts.py\qquad python3 -I -B bounded.py\par}",
        r"The first script tests clipping, simultaneous fibre choices and safety. The second covers 15 local types with 1,841,476 calls of the recursive procedure.\par",
        r"\subsection*{Provenance}",
        inline(note.split("## Provenance")[1].strip())+r"\par",
        r"\vspace{5pt}\textcolor{forest}{\url{https://github.com/elcontemplador/erdos-609-expansion-limits}}"
    ])


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv)>1 else Path("expansions.tex")
    content = [HEADER, REVIEW, paper("01-results.md", "I"), paper("02-background.md", "II"),
               paper("03-cuts.md", "III"), paper("04-step.md","IV"),
               paper("05-count.md","V"), paper("06-trees.md","VI"), checks(), r"\end{document}"]
    target.write_text("\n".join(content)+"\n", encoding="utf-8")
