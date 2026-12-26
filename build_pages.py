# -*- coding: utf-8 -*-
"""Generate the static GitHub Pages copy of endomb.cz."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SITE_URL = "https://msusicky.github.io/endomb_cz"

NAV = [
    ("kdenasnajdete", "Kde nás najdete", "Kde nás najdete"),
    ("kontakt", "Kontakt", "Kontakt"),
    ("ordinacni_hodiny", "Ordinační hodiny", "Ordinační hodiny"),
    ("poradna", "Poradna", "E-poradna"),
    ("odkazy", "Zajímavé odkazy", "Odkazy"),
    ("clanky", "Články", "Články"),
]


def prefix_for(path: str) -> str:
    depth = path.count("/")
    return "../" * depth


def nav_html(prefix: str, active: str | None) -> str:
    items = []
    for i, (slug, title, label) in enumerate(NAV):
        classes = ["leaf"]
        if i == 0:
            classes.append("first")
        if i == len(NAV) - 1:
            classes.append("last")
        is_active = active == slug
        if is_active:
            classes.append("active-trail")
        active_attr = ' class="active"' if is_active else ""
        items.append(
            f'<li class="{" ".join(classes)}"><a href="{prefix}{slug}/" title="{title}"{active_attr}>{label}</a></li>'
        )
    return "\n".join(items)


def layout(
    *,
    path: str,
    title: str,
    heading: str | None,
    body: str,
    breadcrumb: str | None = None,
    active: str | None = None,
    extra_head: str = "",
    home: bool = False,
) -> str:
    prefix = prefix_for(path)
    page_title = (
        "Endokrinologická ambulance v Mladé Boleslavi | MUDr. Zdeněk Sušický"
        if home
        else f"{title} | Endokrinologická ambulance v Mladé Boleslavi"
    )
    heading_html = ""
    if heading:
        heading_html = f'<h2 class="title">{heading}</h2>'
    crumb_html = ""
    if breadcrumb:
        crumb_html = f'<div class="breadcrumb">{breadcrumb}</div>'

    return f"""<!DOCTYPE html>
<html lang="cs">
<head>
  <meta charset="utf-8">
  <title>{page_title}</title>
  <meta name="author" content="Chris Herberte http://www.xweb.com.au">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <link rel="alternate" type="application/rss+xml" title="Endokrinologická ambulance v Mladé Boleslavi RSS" href="{prefix}rss.xml">
  <link rel="shortcut icon" href="{prefix}images/logo.png" type="image/png">
  <link rel="stylesheet" href="{prefix}css/style.css">
  {extra_head}
</head>
<body>
  <div id="container">
    <div id="headerwraper">
      <div id="header">
        <div id="headerleft">
          <a href="{prefix or "./"}" title="Home"><img src="{prefix}images/logo.png" alt="Home"></a>
          <span id="sitename"><a href="{prefix or "./"}" title="Home">Endokrinologická ambulance v Mladé Boleslavi</a></span>
          <span id="slogan">MUDr. Zdeněk Sušický</span>
        </div>
        <div id="headerright"></div>
      </div>
    </div>

    <div id="main">
      <div id="sidebar">
        <div id="block-menu-primary-links" class="block block-menu">
          <h2>Primární odkazy</h2>
          <div class="content">
            <ul class="menu">
{nav_html(prefix, active)}
            </ul>
          </div>
        </div>
        <div id="block-search-0" class="block block-search">
          <h2>Hledat</h2>
          <div class="content">
            <form action="{prefix}hledat/" accept-charset="UTF-8" method="get" id="search-block-form">
              <div class="container-inline">
                <div class="form-item" id="edit-search-block-form-1-wrapper">
                  <label for="edit-search-block-form-1">Hledat na tomto webu: </label>
                  <input type="text" maxlength="128" name="q" id="edit-search-block-form-1" size="15" value="" title="Zadejte hledaný termín." class="form-text">
                </div>
                <input type="submit" name="op" id="edit-submit" value="Hledat" class="form-submit">
              </div>
            </form>
          </div>
        </div>
        <div id="block-node-0" class="block block-node">
          <h2>RSS kanál</h2>
          <div class="content">
            <a href="{prefix}rss.xml" class="feed-icon"><img src="{prefix}images/feed.png" alt="Syndikovat obsah" title="RSS kanál" width="16" height="16"></a>
          </div>
        </div>
      </div>

      <div id="contentwraper">
        <div id="content">
          {heading_html}
          {crumb_html}
          {body}
        </div>
      </div>
      <div class="clear"></div>
    </div>

    <div id="footerwraper">
      <div id="footer">
        <span id="designby">
          &copy; 2008 Endokrinologická ambulance v Mladé Boleslavi : Design by <a href="http://www.xweb.com.au/">Chris Herberte</a>
        </span>
      </div>
    </div>
  </div>
  <script src="{prefix}js/search.js" data-root="{prefix}"></script>
</body>
</html>
"""


def write_page(rel_path: str, html: str) -> None:
    target = ROOT / rel_path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(html, encoding="utf-8")


def node_block(content: str, submitted: bool = True, extra: str = "") -> str:
    submitted_html = '<span class="submitted">autor: admin</span>' if submitted else ""
    return f"""<div class="node">
  <div class="content">
    {content}
    {extra}
  </div>
  {submitted_html}
  <div class="clear"></div>
</div>
"""


HOME_BODY = """
<div class="node sticky">
  <h2><a href="node/26/" title="Informace">Informace</a></h2>
  <div class="content">
    <p>Mapka a rozsah ordinační doby jsou zveřejněny na těchto stránkách.</p>
    <p>Vzhledem k naplněné kapacitě naší ambulance nové pacienty nepřijímáme.</p>
    <p>Ke kontaktu s námi používejte výhradně mailovou komunikaci - mail: <a href="mailto:info@endomb.cz">info@endomb.cz</a>, bližší údaje na tel. čísle 326 101 101</p>
  </div>
  <span class="submitted">autor: admin</span>
  <div class="clear"></div>
  <div class="info">
    <ul class="links inline"><li class="comment_add first last"><span>Přidat komentář</span></li></ul>
  </div>
</div>
<div class="node">
  <h2><a href="node/23/" title="Štítná žláza a těhotenství">Štítná žláza a těhotenství</a></h2>
  <div class="content">
    <p>Význam štítné žlázy v těhotenství je znám již po staletí. Odedávna se dávalo do souvislosti zvětšení objemu krku u mladých žen a těhotenství.<br>
I na některých obrazech starých mistrů a sochách madon si můžeme všimnout strumy.<br>
Dnes víme, že toto zvětšení štítné žlázy souvisí se zvýšenými nároky na produkci tyroxinu v těhotenství.<br>
V těhotenství stoupají hladiny "ženských" hormonů ( např. estrogenu) a v důsledku toho stoupá množství TBG ( bílkoviny vázající tyroxin) a zvyšuje se množství vázaného tyroxinu. Protože biologicky účinný je jen volný tyroxin, musí být jeho hladina udržována v relativně kostantním rozmezí a celková produkce tyroxinu ve štítné žláze se tedy musí zvýšit. S tím souvisí i zvýšená potřeba jodu v těhotenství. Navíc u těhotných dochází i ke zvýšeným ztrátám jodu močí.</p>
  </div>
  <span class="submitted">autor: admin</span>
  <div class="clear"></div>
  <div class="info">
    <ul class="links inline"><li class="comment_add first"><span>Přidat komentář</span></li>
<li class="node_read_more last"><a href="node/23/" title="Přečíst zbytek tohoto příspěvku.">Číst dál</a></li></ul>
  </div>
</div>
<div class="node">
  <h2><a href="node/20/" title="Poruchy funkce štítné žlázy">Poruchy funkce štítné žlázy</a></h2>
  <div class="content">
    <p>Následující výčet není úplný a nezabývá se určitými specifickými situacemi.<br>
Tvorba hormonů ve štítné žláze je řízena hormonem TSH (tyreostimulační hormon). Ten je tvořen v hypofýze (podvěsku mozkovém). Jeho vyplavení je stimulováno hypotalamickým hormonem TRH, tlumeno zpětnou vazbou hormony štítné žlázy. Jeho hladinu běžně stanovují laboratoře, za normální hladinu je obvykle považováno 0,2-4,3 mIU/l.</p>
  </div>
  <span class="submitted">autor: admin</span>
  <div class="clear"></div>
  <div class="info">
    <ul class="links inline"><li class="comment_add first"><span>Přidat komentář</span></li>
<li class="node_read_more last"><a href="node/20/" title="Přečíst zbytek tohoto příspěvku.">Číst dál</a></li></ul>
  </div>
</div>
<div class="node">
  <h2><a href="node/6/" title="Endokrinologie v ČR">Endokrinologie v ČR</a></h2>
  <div class="content">
    <p>V centru pozornosti endokrinologie je studium fyziologie a nemocí žlaz s vnitřní sekrecí. Sledujeme nemocné s onemocněním podvěsku mozkového, nadledvin, štítné žlázy.</p>
    <p>Většina pacientů navštěvujících naši ambulanci jsou pacienti s onemocněním štítné žlázy. Výskyt onemocnění štítné žlázy v naší populaci činí asi 5-7%, většinu postižených tvoří ženy. U žen ve středním věku je udáván výskyt tyreopatií až 15-20%.</p>
  </div>
  <span class="submitted">autor: admin</span>
  <div class="clear"></div>
  <div class="info">
    <ul class="links inline"><li class="comment_add first"><span>Přidat komentář</span></li>
<li class="node_read_more last"><a href="node/6/" title="Přečíst zbytek tohoto příspěvku.">Číst dál</a></li></ul>
  </div>
</div>
<a href="rss.xml" class="feed-icon"><img src="images/feed.png" alt="Syndikovat obsah" title="Endokrinologická ambulance v Mladé Boleslavi RSS" width="16" height="16"></a>
"""

PAGES = {
    "index.html": dict(
        path="",
        title="Úvod",
        heading=None,
        body=HOME_BODY,
        home=True,
    ),
    "kdenasnajdete/index.html": dict(
        path="kdenasnajdete/index.html",
        title="Kde nás najdete",
        heading="Kde nás najdete",
        active="kdenasnajdete",
        breadcrumb='<a href="../">Domů</a>',
        body=node_block(
            """<p>Ambulance sídlí v Mladé Boleslavi, na adrese Nerudova 691.</p>
<p>MAPA:<br>
<a href="https://mapy.cz/zakladni?q=Nerudova%20691%2C%20Mlad%C3%A1%20Boleslav" title="Mapy.cz: Najdete nás zde">Mapy.cz: Najdete nás zde</a></p>
<p><a href="https://mapy.cz/zakladni?q=Nerudova%20691%2C%20Mlad%C3%A1%20Boleslav"><img src="../images/mapa.png" width="550" height="425" alt="Mapa: Nerudova 691, Mladá Boleslav"></a><br>
<small>© Přispěvatelé OpenStreetMap<br>
<a href="https://mapy.cz/zakladni?q=Nerudova%20691%2C%20Mlad%C3%A1%20Boleslav" style="color:#0000FF;text-align:left">Zvětšit mapu</a></small></p>""",
            submitted=False,
        ),
    ),
    "kontakt/index.html": dict(
        path="kontakt/index.html",
        title="Kontakt",
        heading="Kontakt",
        active="kontakt",
        breadcrumb='<a href="../">Domů</a>',
        body=node_block(
            """<p><b>Kontaktní údaje</b><br>
Telefon: 326 101 101<br>
Mobil: 723 162 643 (v ordinační době)</p>
<p>Při požadavku na vyšetření v naší ambulanci uvádějte, prosím, jméno, příjmení , ročník narození a informaci, zda jste u mne byli sledováni v nemocnici, případně jméno lékaře který doporučil Vaše vyšetření na endokrinologii.</p>
<p>Pokud máte konkrétní dotaz a chcete využít email, můžete na adrese <a href="mailto:info@endomb.cz">info@endomb.cz</a><br>
Pokud jste našimi pacienty a chcete využít email, využijte adresu <a href="mailto:poradna@endomb.cz">poradna@endomb.cz</a></p>""",
            submitted=False,
        ),
    ),
    "ordinacni_hodiny/index.html": dict(
        path="ordinacni_hodiny/index.html",
        title="Ordinační hodiny",
        heading="Ordinační hodiny",
        active="ordinacni_hodiny",
        breadcrumb='<a href="../">Domů</a>',
        body=node_block(
            """<p>&nbsp;</p>
<table width="200" cellspacing="1" cellpadding="1" border="2" align="center">
<tbody>
<tr><td><strong>Pondělí </strong></td><td>7-12</td></tr>
<tr><td><strong>Úterý</strong></td><td>7-11:45 12:30-14:45</td></tr>
<tr><td><strong>Středa</strong></td><td>7-11:45 12:30-14:45</td></tr>
<tr><td><strong>Čtvrtek </strong></td><td>7-11:45 12:30-14:45</td></tr>
<tr><td><strong>Pátek</strong></td><td>7-12</td></tr>
</tbody>
</table>
<p class="rtecenter"><em>Přijímáme pouze objednané pacienty. </em></p>""",
            submitted=False,
        ),
    ),
    "poradna/index.html": dict(
        path="poradna/index.html",
        title="E-poradna",
        heading="E-poradna",
        active="poradna",
        breadcrumb='<a href="../">Domů</a>',
        body=node_block(
            """<p>Pokud máte nějaký zajímavý dotaz, pošlete ho na adresu <a href="mailto:poradna@endomb.cz">poradna@endomb.cz</a></p>
<p><i>(Např. podstoupil jsem vyšetření xxx a mám hodnoty xxx. Měl bych se obrátit na lékaře?)</i></p>""",
            submitted=False,
        ),
    ),
    "odkazy/index.html": dict(
        path="odkazy/index.html",
        title="Zajímavé odkazy",
        heading="Zajímavé odkazy",
        active="odkazy",
        breadcrumb='<a href="../">Domů</a>',
        body=node_block(
            """<p>Česká lékařská komora - <a href="http://www.lkcr.cz/" title="http://www.lkcr.cz/">http://www.lkcr.cz/</a></p>
<p>Státní ústav pro kontrolu léčiv - <a href="http://www.sukl.cz/" title="http://www.sukl.cz/">http://www.sukl.cz/</a></p>
<p>Mladoboleslavská nemocnice - <a href="http://www.klaudianovanemocnice.cz/" title="http://www.klaudianovanemocnice.cz/">http://www.klaudianovanemocnice.cz/</a></p>
<p>Databáze lékařů - <a href="http://www.hledamlekare.cz/" title="http://www.hledamlekare.cz/">http://www.hledamlekare.cz/</a></p>
<p>Další databáze lékařů - <a href="http://www.znamylekar.cz/" title="http://www.znamylekar.cz/">http://www.znamylekar.cz/</a></p>
<p>Sousední <a href="http://dermamb.cz">Dermatovenerologická ambulance</a> <a href="http://www.dermamb.cz" title="www.dermamb.cz">www.dermamb.cz</a></p>""",
            submitted=False,
        ),
    ),
    "clanky/index.html": dict(
        path="clanky/index.html",
        title="Články",
        heading="Články",
        active="clanky",
        breadcrumb='<a href="../">Domů</a>',
        body=node_block(
            """<p>Zde se budou postupně objevovat články související s endokrinními chorobami - popis jednotlivých onemocnění, průběh, léčba atd.</p>""",
            extra="""<div id="book-navigation-9" class="book-navigation">
  <ul class="menu">
    <li class="leaf first"><a href="../node/6/">Endokrinologie v ČR</a></li>
    <li class="leaf"><a href="../node/20/">Poruchy funkce štítné žlázy</a></li>
    <li class="leaf last"><a href="../node/23/">Štítná žláza a těhotenství</a></li>
  </ul>
  <div class="page-links clear-block">
    <a href="../node/6/" class="page-next" title="Přejít na další stranu">Endokrinologie v ČR ›</a>
  </div>
</div>""",
        ),
    ),
    "hledat/index.html": dict(
        path="hledat/index.html",
        title="Hledat",
        heading="Hledat",
        breadcrumb='<a href="../">Domů</a>',
        body="""<div class="node">
  <div class="content">
    <p>Zadejte hledaný výraz do vyhledávacího pole v levém sloupci.</p>
    <div id="search-results"></div>
  </div>
</div>""",
    ),
    "node/26/index.html": dict(
        path="node/26/index.html",
        title="Informace",
        heading="Informace",
        breadcrumb='<a href="../../">Domů</a>',
        body="""<div class="node sticky">
  <div class="content">
    <p>Mapka a rozsah ordinační doby jsou zveřejněny na těchto stránkách.</p>
    <p>Vzhledem k naplněné kapacitě naší ambulance nové pacienty nepřijímáme.</p>
    <p>Ke kontaktu s námi používejte výhradně mailovou komunikaci - mail: <a href="mailto:info@endomb.cz">info@endomb.cz</a>, bližší údaje na tel. čísle 326 101 101</p>
  </div>
  <span class="submitted">autor: admin</span>
  <div class="clear"></div>
</div>""",
    ),
    "node/6/index.html": dict(
        path="node/6/index.html",
        title="Endokrinologie v ČR",
        heading="Endokrinologie v ČR",
        breadcrumb='<a href="../../">Domů</a> » <a href="../../clanky/">Články</a>',
        extra_head='<link rel="prev" href="../../clanky/"><link rel="up" href="../../clanky/"><link rel="next" href="../../node/20/">',
        body=node_block(
            """<p>V centru pozornosti endokrinologie je studium fyziologie a nemocí žlaz s vnitřní sekrecí. Sledujeme nemocné s onemocněním podvěsku mozkového, nadledvin, štítné žlázy.</p>
<p>Většina pacientů navštěvujících naši ambulanci jsou pacienti s onemocněním štítné žlázy. Výskyt onemocnění štítné žlázy v naší populaci činí asi 5-7%, většinu postižených tvoří ženy. U žen ve středním věku je udáván výskyt tyreopatií až 15-20%.</p>
<p>Nesnadným úkolem zdravotníků je rozlišení, zda případné patologické výsledky laboratorních testů jsou důsledkem onemocnění endokrinních žlaz samotných nebo jde o následek jiných celkových onemocnění nebo jde o fyziologickou reakci organismu např. na stress.<br>
Proto by laboratorní odběry hormonálních hladin měly být prováděny u výživově stabilizovaných pacientů bez známek akutního onemocnění, ve standartním režimu ( ne např. po noční službě).</p>
<p>Pro správnou činnost štítné žlázy je nezbytný adekvátní příjem jodu. Díky úsilí našich předchůdců endokrinologů padlo rozhodnutí o jodidaci jedlé soli a problematiku jodového deficitu je možné v současné době v naší populaci považovat za vyřešenou. Zvýšené nároky na dodávku jodu jsou v těhotenství a v době kojení, kdy považujeme za nezbytné zdůraznit nutnost zvýšení dodávky jodu v potravě. Je možné doplnění multivitamíny určenými pro těhotné nebo jiný preparát obsahující jod (který je možné zakoupit v lékárně).</p>
<p>V ČR se již několik let hovoří o celoplošném screeningu těhotných. V některých regionech již probíhají pilotní studie. V našem regionu jsme se domluvili na programu sledování tyreopatií u těhotných. Program by měl být zahájen od ledna 2009, v rámci screeningu vrozených vývojových vad bude provedeno i vyšetření TSH, fT4 a antiTPO protilátek.<br>
Budou-li nalezeny hraniční nebo patologické výsledky, bude těmto těhotným doporučeno vyšetření v endokrinologické ambulanci. Toto vyšetření bude provedeno do týdne a rozhodne o potřebě léčby nebo sledování těhotné.<br>
Chtěl bych však zdůraznit, že se těhotné v žádném případě nemusí těchto vyšetření ani jejich výsledků obávat. Pokud absolvují doporučená vyšetření a budou respektovat naše doporučení, neovlivní případné onemocnění štítné žlázy průběh jejich těhotenství.</p>""",
            extra="""<div id="book-navigation-9" class="book-navigation">
  <div class="page-links clear-block">
    <a href="../../clanky/" class="page-previous" title="Přejít na předchozí stranu">‹ Články</a>
    <a href="../../clanky/" class="page-up" title="Přejít na nadřazenou stránku">o úroveň výš</a>
    <a href="../../node/20/" class="page-next" title="Přejít na další stranu">Poruchy funkce štítné žlázy ›</a>
  </div>
</div>""",
        ),
    ),
    "node/20/index.html": dict(
        path="node/20/index.html",
        title="Poruchy funkce štítné žlázy",
        heading="Poruchy funkce štítné žlázy",
        breadcrumb='<a href="../../">Domů</a> » <a href="../../clanky/">Články</a>',
        extra_head='<link rel="prev" href="../../node/6/"><link rel="up" href="../../clanky/"><link rel="next" href="../../node/23/">',
        body=node_block(
            """<p>Následující výčet není úplný a nezabývá se určitými specifickými situacemi.<br>
Tvorba hormonů ve štítné žláze je řízena hormonem TSH (tyreostimulační hormon). Ten je tvořen v hypofýze (podvěsku mozkovém). Jeho vyplavení je stimulováno hypotalamickým hormonem TRH, tlumeno zpětnou vazbou hormony štítné žlázy. Jeho hladinu běžně stanovují laboratoře, za normální hladinu je obvykle považováno 0,2-4,3 mIU/l.</p>
<p>Zvýšení TSH svědčí obvykle o snížení tvorby hormonů ve štítné žláze (hypotyreóza), jeho snížení znamená zpravidla zvýšenou funkci štítné žlázy (hypertyreóza).<br>
Hladinu TSH ovlivní některé léky, těžká akutní onemocnění, hladovění, stres, fyzická aktivita. Proto pro odběry vyžadujeme, aby byly odebrány v normálním stravovacím a životním režimu, bez akutního onemocnění. Tedy zásadně ne po noční směně.</p>
<p>Tyroxin (T4) je vlastní hormon štítné žlázy, jeho uvolnění je stimulováno tyreostimulačním hormonem (TSH - viz výše). K jeho tvorbě je nezbytný přísun jodu. Laboratoře stanovují jednak celkový tyroxin (T4), jednak volný tyroxin ( fT4 resp. volný T4). Přednost dáváme stanovení volného tyroxinu, protože hladina celkového T4 je ovlivňována současnou medikací a hladinou TBG ( bílkoviny vázající tyroxin). Za normální hladinu T4 se považují hodnoty 60-150 nmol/l, v případě fT4 pak hladiny 12-23,5 pmol/l.<br>
Snížená hladina tyroxinu svědčí pro snížení tvorby hormonů ve štítné žláze (hypotyreózu), jeho zvýšení se vyskytuje při zvýšené funkci štítné žlázy (hypertyreóze).</p>
<p>Trijodtyronin (T3) je nejúčinnějším hormonem štítné žlázy, vzniká dejodací z T4. Jeho stanovení nepatří k základnímu vyšetření funkce štítné žlázy.</p>
<p>Pro posouzení funkce štítné žlázy je nezbytný odběr TSH spolu s T4 nebo lépe TSH s fT4. Zvýšení TSH spolu se snížením T4 (fT4) svědčí pro hypotyreózu periferní (snížení funkce štítné žlázy), snížení TSH spolu se zvýšením T4 (fT4) svědčí pro periferní hypertyreózu (tyreotoxikózu, zvýšení funkce štítné žlázy).</p>
<p>O poruše funkce štítné žlázy nás informují i některé klinické příznaky. Protože jsou vesměs nespecifické, nutí nás na poruchu funkce štítné žlázy myslet. Měli bychom tedy laboratorní odběry provést, ale definitivní vyjádření o funkci štítné žlázy je možné až na základě výsledků laboratorních testů.</p>""",
            extra="""<div id="book-navigation-9" class="book-navigation">
  <div class="page-links clear-block">
    <a href="../../node/6/" class="page-previous" title="Přejít na předchozí stranu">‹ Endokrinologie v ČR</a>
    <a href="../../clanky/" class="page-up" title="Přejít na nadřazenou stránku">o úroveň výš</a>
    <a href="../../node/23/" class="page-next" title="Přejít na další stranu">Štítná žláza a těhotenství ›</a>
  </div>
</div>""",
        ),
    ),
    "node/23/index.html": dict(
        path="node/23/index.html",
        title="Štítná žláza a těhotenství",
        heading="Štítná žláza a těhotenství",
        breadcrumb='<a href="../../">Domů</a> » <a href="../../clanky/">Články</a>',
        extra_head='<link rel="prev" href="../../node/20/"><link rel="up" href="../../clanky/">',
        body=node_block(
            """<p>Význam štítné žlázy v těhotenství je znám již po staletí. Odedávna se dávalo do souvislosti zvětšení objemu krku u mladých žen a těhotenství.<br>
I na některých obrazech starých mistrů a sochách madon si můžeme všimnout strumy.<br>
Dnes víme, že toto zvětšení štítné žlázy souvisí se zvýšenými nároky na produkci tyroxinu v těhotenství.<br>
V těhotenství stoupají hladiny "ženských" hormonů ( např. estrogenu) a v důsledku toho stoupá množství TBG ( bílkoviny vázající tyroxin) a zvyšuje se množství vázaného tyroxinu. Protože biologicky účinný je jen volný tyroxin, musí být jeho hladina udržována v relativně kostantním rozmezí a celková produkce tyroxinu ve štítné žláze se tedy musí zvýšit. S tím souvisí i zvýšená potřeba jodu v těhotenství. Navíc u těhotných dochází i ke zvýšeným ztrátám jodu močí.<br>
Při nedostatku jodu štítná žláza nemůže produkovat dostatečné množství hormonů, zvětšuje se a uzlovatí.<br>
Hluboký nedostatek jodu a tyroxinu vede k poruchám vývoje plodu a k poruše psychiky a růstu u novorozence - tedy kretenismu. Kretenismus se naštěstí již v naší populaci nevyskytuje.<br>
V nedávné době se však zjistilo, že i mírnější nedostatek jodu nebo tyroxinu negativně ovlivňuje vývoj plodu a může vést k poruchám psychomotorického vývoje narozených dětí a k poruše intelektu, který je mnohdy zjistitelný až v období školní docházky. Se sníženou hladinou tyroxinu u matky mohou souviset poruchy pozornosti, syndrom hyperaktivity u dítěte.</p>
<p>Výskyt poruch funkce štítné žlázy u těhotných se odhaduje na 5-10%. To vedlo k hledání rizikových skupin pacientek, které by měly mít v období těhotenství provedeny odběry ke stanovení hormonů štítné žlázy.<br>
Jsou to ženy s výskytem tyreopatií v rodinné anamnéze, s laboratorními nebo klinickými příznaky poruchy funkce štítné žlázy, diabetičky, ženy léčené pro neplodnost, s předčasným porodem nebo spontánním potratem v anamnéze, s léčbou štítné žlázy před těhotenstvím, s anamnézou ozáření v oblasti krku nebo horní poloviny těla, léčbou interferonem nebo lithiem. </p>
<p>V některých oblastech se v současné době provádí celoplošný screening (vyšetření všech těhotných co nejdříve po zjištění těhotenství), vyšetřujeme TSH, fT4 a antiTPO protilátky.<br>
Vyhodnocení výsledků hormonálních hladin v těhotenství však není jednoduché, protože je třeba vzít v úvahu, v kolikátém týdnu těhotenství byly odběry prováděny. Například zvýšení hCG (choriového gonadotropinu) v počátku těhotenství zvyšuje produkci tyroxinu ve štítné žláze a v tomto období není převapením nález snížení hladiny TSH.</p>
<p>Neléčená porucha funkce štítné žlázy může tedy průběh těhotenství komplikovat. Pokud je však včas zachycena, správně diagnostikována a odpovídajícím způsobem léčena, průběh těhotenství nezkomplikuje.</p>
<p>Ženy, které se pro onemocnění štítné žlázy léčí, by v případě těhotenství neměly léčbu přerušit, ale měly by těhotenství ohlásit svému endokrinologovi a domluvit se na způsobu sledování v těhotenství. Zpravidla je z výše uvedených důvodů potřebné v těhotenství dávku užívaných hormonů štítné žlázy zvýšit.</p>
<p>U většiny těhotných je třeba zvýšit dodávku jodu ve stravě. Je nezbytné, aby měla matka během těhotenství a kojení  zajištěn dostatečný přísun jodu pro činnost vlastní i plodové štítné žlázy. Pro štítnou žlázu plodu dodává jod matka a také pro novorozence je přívod jodu zajištěn v mateřském mléce. V těhotenství a během kojení je třeba zvýšit konzumaci mořských produktů na dvě hlavní jídla týdně, přidat i jodem obohacené potraviny. Je možné podávat i jodové tablety (Jodid) nebo multivitamínové tablety obsahující jod. Zvýšení konzumace stolní soli obohacené jodem z důvodů zvýšení příjmu jodu považujeme za nevhodné.</p>""",
            extra="""<div id="book-navigation-9" class="book-navigation">
  <div class="page-links clear-block">
    <a href="../../node/20/" class="page-previous" title="Přejít na předchozí stranu">‹ Poruchy funkce štítné žlázy</a>
    <a href="../../clanky/" class="page-up" title="Přejít na nadřazenou stránku">o úroveň výš</a>
  </div>
</div>""",
        ),
    ),
    "node/17/index.html": dict(
        path="node/17/index.html",
        title="Veselé Vánoce",
        heading="Veselé Vánoce",
        breadcrumb='<a href="../../">Domů</a>',
        body=node_block(
            '<img src="../../images/MerryChristmas_0.jpg" alt="Veselé Vánoce" title="Veselé Vánoce" width="400" height="300">'
        ),
    ),
    "node/19/index.html": dict(
        path="node/19/index.html",
        title="Veselé Vánoce",
        heading="Veselé Vánoce",
        breadcrumb='<a href="../../">Domů</a>',
        body=node_block(
            """<h1>Klidné prožití svátků vánočních a šťastný nový rok 2012.</h1>
<p>&nbsp;</p>
<p style="text-align:center"><img alt="" src="../../images/MerryChristmas_0.jpg"></p>"""
        ),
    ),
    "node/21/index.html": dict(
        path="node/21/index.html",
        title="Zahájení provozu",
        heading="Zahájení provozu",
        breadcrumb='<a href="../../">Domů</a>',
        body=node_block(
            "<p>Otevřeli jsme pro Vás novou endokrinologickou ambulanci. Nabízíme zlepšení dostupnosti endokrinologické péče v regionu, časové a elektronické objednávání pacientů se zkrácením objednací a čekací doby. Mapka a rozsah ordinační doby jsou zveřejněny na těchto stránkách. Objednávání je možné emailem, telefonátem na mobil v pracovní době nebo na pevnou linku, kde je nyní záznamník. Abychom Vás mohli objednat, prosíme o sdělení jména, příjmení, ročníku narození a sdělení kontaktu na Vás.</p>"
        ),
    ),
    "node/24/index.html": dict(
        path="node/24/index.html",
        title="7.5.2009 poradna uzavřena",
        heading="7.5.2009 poradna uzavřena",
        breadcrumb='<a href="../../">Domů</a>',
        body=node_block(
            """<p>7.5.2009 bude endokrinologická poradna uzavřena z důvodu konání výběrového řízení na Krajském úřadě.</p>
<p>Pokud jste objednáni na tento den, kontaktujte nás prosím pro přeobjednání. Za způsobené komplikace se omlouváme.</p>"""
        ),
    ),
    "404.html": dict(
        path="404.html",
        title="Stránka nenalezena",
        heading="Stránka nenalezena",
        breadcrumb='<a href="./">Domů</a>',
        body=node_block(
            "<p>Požadovaná stránka nebyla nalezena. Pokračujte prosím z <a href=\"./\">úvodní stránky</a>.</p>",
            submitted=False,
        ),
    ),
}


ALIASES = {
    "node/1/index.html": "../kdenasnajdete/",
    "node/2/index.html": "../kontakt/",
    "node/3/index.html": "../ordinacni_hodiny/",
    "node/5/index.html": "../poradna/",
    "node/8/index.html": "../odkazy/",
    "node/9/index.html": "../clanky/",
}


SEARCH_INDEX = [
    {
        "url": "",
        "title": "Úvod",
        "text": "Informace Mapka a rozsah ordinační doby jsou zveřejněny na těchto stránkách. Vzhledem k naplněné kapacitě naší ambulance nové pacienty nepřijímáme. Ke kontaktu s námi používejte výhradně mailovou komunikaci.",
    },
    {
        "url": "kdenasnajdete/",
        "title": "Kde nás najdete",
        "text": "Ambulance sídlí v Mladé Boleslavi, na adrese Nerudova 691.",
    },
    {
        "url": "kontakt/",
        "title": "Kontakt",
        "text": "Telefon 326 101 101 Mobil 723 162 643 info@endomb.cz poradna@endomb.cz",
    },
    {
        "url": "ordinacni_hodiny/",
        "title": "Ordinační hodiny",
        "text": "Pondělí 7-12 Úterý Středa Čtvrtek 7-11:45 12:30-14:45 Pátek 7-12 Přijímáme pouze objednané pacienty.",
    },
    {
        "url": "poradna/",
        "title": "E-poradna",
        "text": "Pokud máte nějaký zajímavý dotaz, pošlete ho na adresu poradna@endomb.cz",
    },
    {
        "url": "odkazy/",
        "title": "Zajímavé odkazy",
        "text": "Česká lékařská komora Státní ústav pro kontrolu léčiv Mladoboleslavská nemocnice Databáze lékařů Dermatovenerologická ambulance",
    },
    {
        "url": "clanky/",
        "title": "Články",
        "text": "Zde se budou postupně objevovat články související s endokrinními chorobami.",
    },
    {
        "url": "node/26/",
        "title": "Informace",
        "text": "Mapka a rozsah ordinační doby jsou zveřejněny na těchto stránkách. Nové pacienty nepřijímáme.",
    },
    {
        "url": "node/6/",
        "title": "Endokrinologie v ČR",
        "text": "Studium fyziologie a nemocí žlaz s vnitřní sekrecí. Štítná žláza, jod, screening těhotných.",
    },
    {
        "url": "node/20/",
        "title": "Poruchy funkce štítné žlázy",
        "text": "TSH TRH hypotyreóza hypertyreóza tyroxin T4 fT4 trijodtyronin T3",
    },
    {
        "url": "node/23/",
        "title": "Štítná žláza a těhotenství",
        "text": "Význam štítné žlázy v těhotenství jod tyroxin screening těhotných",
    },
]


RSS = f"""<?xml version="1.0" encoding="utf-8"?>
<rss version="2.0">
<channel>
  <title>Endokrinologická ambulance v Mladé Boleslavi</title>
  <link>{SITE_URL}/</link>
  <description></description>
  <language>cs</language>
  <item>
    <title>Informace</title>
    <link>{SITE_URL}/node/26/</link>
    <description>Mapka a rozsah ordinační doby jsou zveřejněny na těchto stránkách. Vzhledem k naplněné kapacitě naší ambulance nové pacienty nepřijímáme.</description>
  </item>
  <item>
    <title>Štítná žláza a těhotenství</title>
    <link>{SITE_URL}/node/23/</link>
    <description>Význam štítné žlázy v těhotenství je znám již po staletí.</description>
  </item>
  <item>
    <title>Poruchy funkce štítné žlázy</title>
    <link>{SITE_URL}/node/20/</link>
    <description>Tvorba hormonů ve štítné žláze je řízena hormonem TSH.</description>
  </item>
  <item>
    <title>Endokrinologie v ČR</title>
    <link>{SITE_URL}/node/6/</link>
    <description>V centru pozornosti endokrinologie je studium fyziologie a nemocí žlaz s vnitřní sekrecí.</description>
  </item>
</channel>
</rss>
"""


def alias_page(target: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="cs">
<head>
  <meta charset="utf-8">
  <meta http-equiv="refresh" content="0; url={target}">
  <link rel="canonical" href="{target}">
  <title>Přesměrování</title>
</head>
<body>
  <p><a href="{target}">Pokračovat</a></p>
</body>
</html>
"""


def main() -> None:
    for rel, kwargs in PAGES.items():
        write_page(rel, layout(**kwargs))
    for rel, target in ALIASES.items():
        write_page(rel, alias_page(target))
    (ROOT / "search-index.json").write_text(
        json.dumps(SEARCH_INDEX, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (ROOT / "rss.xml").write_text(RSS, encoding="utf-8")


if __name__ == "__main__":
    main()
