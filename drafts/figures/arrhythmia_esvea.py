"""Draws drafts/figures/arrhythmia_esvea.(png|svg). Schematic beat timings, not patient data."""
import matplotlib
matplotlib.use('Agg')
matplotlib.rcParams['font.family'] = ['Liberation Sans', 'DejaVu Sans']
import matplotlib.pyplot as plt
from pathlib import Path

INK, MUTED, GRID = '#191919', '#595959', '#e4e4e4'
NORMAL, COUNT, LOOK = '#8a8a8a', '#257de0', '#f47230'
DUR = 10.0


def strip(intervals, start=0.4):
    """intervals: list of (seconds, kind). Returns [(time, kind)] starting with one normal beat."""
    t, out = start, [(start, 'n')]
    for dt, k in intervals:
        t += dt
        if t > DUR:
            break
        out.append((t, k))
    return out


N = (0.85, 'n')
A = [
    ('Single extra atrial beat', 'PAC', 'One early beat, then a short pause',
     strip([N]*3 + [(.52, 'c'), (1.0, 'n')] + [N]*3 + [(.52, 'c'), (1.0, 'n')] + [N]*5)),
    ('Atrial pair', 'Couplet', 'Two early beats together',
     strip([N]*4 + [(.52, 'c'), (.5, 'c'), (1.0, 'n')] + [N]*8)),
    ('Atrial bigeminy', 'Every second beat is extra', 'Short, long, short, long',
     strip([N] + [(.55, 'c'), (1.0, 'n')]*8)),
    ('Atrial run or atrial tachycardia', '3 or more in a row', 'Sudden fast group, then normal',
     strip([N]*3 + [(.5, 'c')] + [(.42, 'c')]*6 + [(1.0, 'n')] + [N]*8)),
    ('Blocked extra atrial beat', 'The beat makes no pulse', 'Only a pause is seen, so it is missed',
     strip([N]*4 + [(.5, 'x'), (.85, 'n')] + [N]*8)),
]
B = [
    ('Extra ventricular beat', 'PVC', 'Early beat and a longer pause',
     strip([N]*3 + [(.52, 'l'), (1.18, 'n')] + [N]*3 + [(.52, 'l'), (1.18, 'n')] + [N]*5)),
    ('Short ventricular run', 'Short VT', 'Looks like an atrial run',
     strip([N]*4 + [(.48, 'l')] + [(.42, 'l')]*4 + [(1.18, 'n')] + [N]*8)),
    ('AVNRT or AVRT', 'Electrical circuit', 'Sudden, fast and even',
     strip([N]*3 + [(.45, 'l')] + [(.38, 'l')]*11 + [(1.0, 'n')] + [N]*6)),
    ('Atrial fibrillation', 'AF', 'No pattern at all',
     strip([(d, 'l') for d in (.62, .95, .5, .78, 1.1, .55, .7, .48, .98, .6, .83, .52, 1.02, .66, .9)])),
    ('Atrial flutter, uneven', 'Conduction changes', 'Jumps between a few set spacings',
     strip([(d, 'l') for d in (.5, .5, .75, .5, 1.0, .5, .75, .75, .5, .5, 1.0, .5, .75, .5, .5)])),
    ('Dropped beats or sinus pauses', 'Second-degree heart block', 'Gap with no early beat',
     strip([N]*3 + [(1.7, 'l')] + [N]*3 + [(1.7, 'l')] + [N]*4)),
    ('Breathing-related change', 'Sinus arrhythmia', 'Slow, smooth speeding and slowing',
     strip([(d, 'l') for d in (.95, .88, .78, .7, .68, .74, .84, .94, .98, .9, .8, .7, .68)])),
]
C = [
    ('Fast sinus rhythm', 'Sinus tachycardia', 'Fast but steady', strip([(.5, 'n')]*25)),
    ('Slow sinus rhythm', 'Sinus bradycardia', 'Slow but steady', strip([(1.25, 'n')]*12)),
    ('Slow conduction inside the heart', 'First-degree or bundle branch block', 'Beat spacing is normal', strip([N]*14)),
    ('Complete heart block', 'Third-degree', 'Very slow but steady', strip([(1.6, 'n')]*8)),
]
GROUPS = [
    ('✓  COUNTS TOWARDS ESVEA', 'The extra beat starts in the atria', COUNT, A),
    ('!  DOES NOT COUNT, BUT THE WATCH MAY CONFUSE IT', 'Uneven spacing can be mistaken for extra atrial beats', LOOK, B),
    ('✕  CANNOT CONTRIBUTE', 'No extra beat and no uneven spacing', NORMAL, C),
]

rows = sum(len(g[3]) for g in GROUPS)
H = rows + len(GROUPS)*1.25 + .2
fig = plt.figure(figsize=(12, 11.6), facecolor='white')
ax = fig.add_axes([0.02, 0.055, 0.96, 0.855])
ax.set_xlim(-4.6, 14.6); ax.set_ylim(H, -.1); ax.axis('off')
fig.text(.02, .972, 'Which arrhythmias can add to the ESVEA count?', fontsize=19, weight='bold', color=INK, va='top')
fig.text(.02, .939, 'Each mark is one heartbeat over about 10 seconds. The watch sees only the spacing between marks, not where a beat starts.',
         fontsize=11.5, color=MUTED, va='top')
y = .1
for title, sub, col, items in GROUPS:
    ax.add_patch(plt.Rectangle((-4.6, y+.12), .1, .72, color=col, lw=0))
    ax.text(-4.35, y+.48, title, fontsize=12.5, weight='bold', color=INK, va='center')
    ax.text(14.6, y+.48, sub, fontsize=11, color=MUTED, va='center', ha='right')
    y += 1.05
    for name, alt, note, beats in items:
        m = y+.45
        ax.plot([-4.6, 14.6], [y+.97]*2, color=GRID, lw=.8)
        ax.text(-4.35, m-.17, name, fontsize=11, color=INK, va='center')
        ax.text(-4.35, m+.21, alt, fontsize=9.5, color=MUTED, va='center')
        ax.plot([0, DUR], [m+.3]*2, color='#cfcfcf', lw=1)
        for t, k in beats:
            if k == 'x':
                ax.plot([t, t], [m+.3, m-.3], color=COUNT, lw=2, ls=(0, (1.5, 1.5)))
                ax.plot([t], [m-.3], 'o', ms=7, mfc='white', mec=COUNT, mew=1.6)
                continue
            c = {'n': NORMAL, 'c': COUNT, 'l': LOOK}[k]
            ax.plot([t, t], [m+.3, m-.3 if k != 'n' else m-.16], color=c, lw=2.4, solid_capstyle='round')
            if k == 'c':
                ax.plot([t], [m-.3], 'o', ms=7, color=COUNT)
            elif k == 'l':
                ax.plot([t], [m-.3], 'D', ms=5.5, color=LOOK)
        ax.text(10.45, m, note, fontsize=10.5, color=INK, va='center')
        y += 1
    y += .2
# legend
lx = fig.add_axes([0.02, .008, .96, .035]); lx.axis('off'); lx.set_xlim(0, 100); lx.set_ylim(0, 1)
for x, mk, c, mf, lab in ((1, 'o', COUNT, COUNT, 'Extra atrial beat, counts'), (22.5, 'o', COUNT, 'white', 'Extra atrial beat with no pulse'),
                          (48, 'D', LOOK, LOOK, 'Beat that may be counted by mistake'), (77, '|', NORMAL, NORMAL, 'Ordinary beat')):
    lx.plot([x], [.62], mk, ms=8 if mk != '|' else 13, mec=c, mfc=mf, mew=1.8 if mk != 'D' else 0)
    lx.text(x+1.3, .62, lab, fontsize=10.5, color=INK, va='center')
fig.text(.98, .004, 'Schematic drawing. Timings are illustrative, not patient data.', fontsize=9, color=MUTED, ha='right', va='bottom')
out = Path(__file__).with_name('arrhythmia_esvea')
fig.savefig(f'{out}.png', dpi=190); fig.savefig(f'{out}.svg')
