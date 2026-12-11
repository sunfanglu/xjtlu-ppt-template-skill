"""Optional plotting settings; importing this module does not require Matplotlib."""
PALETTE={'navy':'#080746','purple':'#B14DAD','gray':'#53596A','pale':'#F2F2F7',
         'teal':'#238A8D','orange':'#CA7618'}
def apply_xjtlu_style(plt, font='Helvetica Neue'):
    """Apply only to an explicitly requested external figure, never to the deck template."""
    plt.rcParams.update({'font.family':'sans-serif','font.sans-serif':[font,'Hiragino Sans GB','Arial','DejaVu Sans'],
        'font.size':14,'axes.labelsize':14,'axes.titlesize':18,'xtick.labelsize':12,'ytick.labelsize':12,
        'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':PALETTE['gray'],
        'text.color':PALETTE['navy'],'axes.labelcolor':PALETTE['gray'],'legend.frameon':False,
        'figure.facecolor':'white','savefig.dpi':240,'pdf.fonttype':42,'svg.fonttype':'none'})
def save_figure(fig,base):
    from pathlib import Path
    base=Path(base);paths=[base.with_suffix('.png'),base.with_suffix('.svg')]
    if any(p.exists() for p in paths):raise FileExistsError('Refusing existing figure output')
    base.parent.mkdir(parents=True,exist_ok=True)
    for p in paths:fig.savefig(p,bbox_inches='tight',facecolor='white')
    return [str(p) for p in paths]
