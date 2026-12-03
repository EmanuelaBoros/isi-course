import html, json, pathlib
OUT = pathlib.Path(__file__).resolve().parent.parent / "docs"
E = html.escape

def q(s): return E(s, quote=True)


import re
GL = {
 "balise": "Un mot entre chevrons, comme <section>, qui dit au navigateur ce qu'est un morceau de la page. Elle s'ouvre (<p>) et se ferme (</p>).",
 "attribut": "Une information ajoutée dans une balise ouvrante : nom=\"valeur\". Exemple : class=\"menu\".",
 "id": "Identifiant : un nom UNIQUE donné à un élément (id=\"recherche\"). Une seule fois par page. En CSS : #recherche.",
 "classe": "Un nom que l'on peut donner à plusieurs éléments (class=\"erreur\"). En CSS : .erreur.",
 "enfant direct": "Un élément placé juste à l'intérieur d'un autre, sans élément intermédiaire. <header> dans <body> : enfant direct. <header> dans <main> dans <body> : plus un enfant direct de body.",
 "front": "La partie qui s'exécute dans VOTRE navigateur : la page (HTML, CSS) et le JavaScript.",
 "back": "La partie qui s'exécute sur le SERVEUR : le PHP et la base de données. Vous ne la voyez pas.",
 "JSON": "Un format texte pour échanger des données entre programmes, par exemple {\"nom\": \"Pikachu\", \"niveau\": 12}.",
 "requête SQL": "Une phrase en langage SQL qui demande quelque chose à la base de données, par exemple SELECT * FROM ma_table.",
 "base de données": "Un grand classeur organisé en tables (comme des feuilles de tableur) où sont rangées les informations.",
 "table": "Dans une base de données : un tableau avec des colonnes (nom, ville...) et une ligne par élément.",
 "jointure": "Une façon de relier deux tables grâce à une colonne qui les relie (JOIN ... ON ...).",
 "clé primaire": "La colonne (souvent id) qui identifie chaque ligne d'une table de façon unique.",
 "clé étrangère": "Une colonne qui contient l'id d'une ligne d'une AUTRE table. C'est le lien entre deux tables.",
 "console": "La fenêtre des outils de développement du navigateur (F12) où le programme écrit ses messages et ses erreurs.",
 "defer": "Attribut du <script> : « attends que toute la page soit chargée avant de m'exécuter ».",
 "formulaire": "La balise <form> : une zone avec des champs et un bouton pour envoyer une information.",
 "HTML": "Le langage qui décrit la STRUCTURE d'une page : titres, paragraphes, formulaires...",
 "CSS": "Le langage qui décrit l'APPARENCE d'une page : couleurs, tailles, positions.",
 "JavaScript": "Le langage de programmation qui s'exécute dans le navigateur et rend la page interactive.",
 "PHP": "Un langage de programmation qui s'exécute sur le serveur, ici pour interroger la base de données.",
 "serveur": "Un ordinateur toujours allumé qui répond aux demandes des autres (envoyer une page, une donnée...).",
 "HTTP": "Le protocole (les règles) utilisé par le navigateur et les serveurs web pour s'échanger des pages.",
 "port": "Un numéro de « porte » sur un serveur. Chaque service écoute sur son port : un pour SSH, un pour le web.",
 "SSH": "Un moyen de se connecter à un serveur à distance et de taper des commandes dessus, de façon sécurisée.",
 "SFTP": "Un moyen d'envoyer des fichiers vers un serveur de façon sécurisée (par exemple avec FileZilla).",
 "Apache": "Le logiciel qui transforme un ordinateur en serveur web : il envoie vos pages aux navigateurs.",
 "IP": "Adresse d'une machine sur un réseau, par exemple 10.192.12.11.",
 "conteneur": "Un mini-ordinateur virtuel isolé sur le serveur. Chaque étudiant a le sien.",
 "empreinte": "Une suite de caractères (SHA256:…) qui identifie un serveur, comme sa signature. Elle permet de vérifier que vous vous connectez bien au bon serveur.",
 "machine virtuelle": "Un ordinateur simulé par un logiciel : il tourne dans une fenêtre de votre navigateur, avec son propre système (ici Linux), sans toucher à votre vrai ordinateur.",
 "adresse MAC": "Le numéro d'identité unique d'une carte réseau (exemple : 02:1A:2B:3C:4D:5E). Il sert à se parler sur le même réseau local.",
 "shell": "Le programme qui lit les commandes que vous tapez dans le terminal et les exécute. Le plus courant sous Linux s'appelle bash.",
 "DOM": "Document Object Model : l'arbre des balises d'une page, construit par le navigateur. JavaScript peut le modifier pendant que la page est affichée.",
 "SGBD": "Système de Gestion de Base de Données : le logiciel qui stocke les tables et répond aux requêtes SQL (MySQL, PostgreSQL, Oracle…).",
 "sudo": "Devant une commande, exécute celle-ci avec les droits de l'administrateur. À utiliser seulement quand c'est nécessaire.",
 "terminal": "Une fenêtre où l'on tape des commandes au clavier au lieu de cliquer.",
 "Live Server": "Une extension de VS Code qui ouvre votre page dans le navigateur et la recharge à chaque enregistrement.",
}
LEX_TP = ["HTML","CSS","JavaScript","balise","attribut","id","classe","enfant direct","front","back","JSON","base de données","table","requête SQL","clé primaire","clé étrangère","jointure","console","defer","formulaire","Live Server"]
LEX_PJ = ["serveur","conteneur","IP","port","HTTP","SSH","SFTP","empreinte","Apache","terminal","front","back","PHP","base de données","requête SQL","jointure","console","defer"]

def gloss(h):
    def f(m):
        key, disp = m.group(1), m.group(2) or m.group(1)
        return f'<span class="gl" tabindex="0" data-def="{q(GL[key])}">{disp}</span>'
    return re.sub(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]", f, h)

def lexique(keys):
    dl = "".join(f"<dt>{E(k)}</dt><dd>{E(GL[k])}</dd>" for k in keys)
    return f'<section class="step rv" id="lexique"><h2>Lexique</h2><p class="lead">Tous les mots difficiles de cette page. Dans le texte, ils sont soulignés en pointillés : passez la souris dessus (ou touchez-les) pour lire leur définition.</p><div class="card"><dl class="lexique">{dl}</dl></div></section>'

def pas(items):
    out = ""
    for title, text, hint in items:
        h = f'<details class="hint"><summary>Un coup de pouce</summary><div class="in">{hint}</div></details>' if hint else ""
        out += f"<li><h4>{title}</h4><p>{text}</p>{h}</li>"
    return f'<ol class="pas">{out}</ol>'

def box(kind, body):
    return f'<div class="callout {kind}">{body}</div>'

def stuck():
    return box("stuck", '<ol><li>Ouvrez la <strong>console</strong> (<span class="kbd">F12</span>) et rechargez la page.</li><li>Lisez le <strong>premier</strong> message rouge, en entier : il dit quel élément manque ou est mal nommé.</li><li>Comparez avec le cahier des charges, <strong>lettre par lettre</strong> (majuscules, accents, tirets).</li><li>Avez-vous <strong>enregistré</strong> (<span class="kbd">Ctrl</span>+<span class="kbd">S</span>) puis <strong>rechargé</strong> (<span class="kbd">F5</span>) ?</li><li>Toujours bloqué(e) ? Appelez l\'enseignant en montrant <em>le message de la console</em> : c\'est la première chose qu\'il vous demandera.</li></ol>')

def anat_html():
    return '<div class="anat-wrap"><div class="anat"><span class="a1" data-l="balise ouvrante">&lt;section</span> <span class="a2" data-l="nom de l\'attribut">id</span>=<span class="a3" data-l="valeur">"recherche"</span><span class="a1">&gt;</span><span class="a4" data-l="contenu">du texte, ou d\'autres balises</span><span class="a1" data-l="balise fermante">&lt;/section&gt;</span></div></div>'

def css_anat():
    return '<div class="anat-wrap"><div class="anat"><span class="a1" data-l="sélecteur : QUI ?">header</span> {<span class="a2" data-l="propriété : QUOI changer ?"> background</span>: <span class="a3" data-l="valeur : COMMENT ?">tomato</span>; }</div></div>'

def page(title, body, active, side=""):
    nav = [("index.html", "Accueil"), ("bases.html", "Bases"), ("tp.html", "TP"), ("projet.html", "Projet")]
    links = "".join(f'<a href="{h}"{" class=on" if h == active else ""}>{t}</a>' for h, t in nav)
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)} · ISI L1 · La Rochelle Université</title>
<meta name="description" content="Introduction aux Systèmes Informatiques : comprendre pas à pas ce qu'il faut faire dans les TP et le projet, avec des animations.">
<link rel="stylesheet" href="css/site.css">
<script src="js/site.js" defer></script>
</head>
<body>
<div id="progress"></div>
<header class="topbar"><div class="in"><a class="brand" href="index.html"> ISI · L1</a><nav>{links}</nav></div></header>
{gloss(body)}
<footer class="site"><div class="wrap">Introduction aux Systèmes Informatiques · L1 Informatique · La Rochelle Université<br>Site réalisé par Emanuela Boros · les sujets officiels (PDF) restent la référence.</div></footer>
</body>
</html>
"""

SC = {
 "pokemons": dict(sql="SELECT * FROM pok_dresseurs", cols=["id","nom","ville","badges"],
    rows=[[1,"Sacha","Bourg Palette",3],[2,"Ondine","Azuria",2],[3,"Pierre","Argenta",1]], url="…/pokemons/public/api/query"),
 "projet": dict(sql="SELECT * FROM dresseurs", cols=["id","nom","ville","badges"],
    rows=[[1,"Sacha","Bourg Palette",3],[2,"Ondine","Azuria",2],[3,"Pierre","Argenta",1]], url="http://10.192.12.11/pokemons/query.php", field="texteRequete",
    note="D'après le programme fourni (gestionFormulaire.js). Les lignes de résultat sont un exemple."),
 "autoecole": dict(sql="SELECT * FROM moniteurs", cols=["id","nom","prenom"],
    rows=[[1,"Dubois","Marc"],[2,"Lefort","Anne"],[3,"Girard","Paul"]], url="…/autoecole/public/api/query"),
}

def flow(key, dblabel):
    c = SC.get(key, SC["pokemons"])
    cols, rows, sql = c["cols"], c["rows"], c["sql"]
    as_table = "\n".join(["  ".join(str(x).ljust(13) for x in cols)] + ["  ".join(str(x).ljust(13) for x in r) for r in rows])
    as_json = "[\n" + ",\n".join("  " + json.dumps(dict(zip(cols, r)), ensure_ascii=False) for r in rows) + "\n]"
    steps = [
     dict(f="page", t="js", tag="SQL", title="Vous écrivez une requête", text="Dans votre page, vous tapez une requête SQL puis vous cliquez sur « Exécuter ». Le programme JavaScript (script.js) est prévenu du clic et lit ce que vous avez écrit.", box="Ce qui voyage : le texte de la requête", msg=sql),
     dict(f="js", t="php", tag="HTTP", title="Le JavaScript appelle le serveur", text="Le JavaScript envoie la requête sur le réseau, au programme PHP qui tourne sur le serveur. C'est un message HTTP de type POST.", box="Ce qui voyage : un message HTTP", msg=('POST ' + c["url"] + '\n' + c["field"] + ' = "' + sql + '"') if c.get("field") else ('POST ' + c["url"] + '\n{ "requete": "' + sql + '" }')),
     dict(f="php", t="db", tag="SQL", title="Le PHP interroge la base", text="Le PHP ne contient pas les données : il pose la question à la base de données, avec la requête SQL reçue.", box="Ce qui voyage : la requête SQL", msg=sql),
     dict(f="db", t="php", tag="lignes", title="La base répond", text="La base cherche les lignes demandées et les renvoie au PHP, sous forme de tableau brut.", box="Ce qui voyage : les lignes trouvées", msg=as_table),
     dict(f="php", t="js", tag="JSON", title="Le PHP renvoie du JSON", text="Le PHP range ces lignes dans un format texte standard, le JSON, et le renvoie au JavaScript.", box="Ce qui voyage : du JSON", msg=as_json),
     dict(f="js", t="page", tag="HTML", title="Le tableau s'affiche dans votre page", text="Le JavaScript transforme le JSON en tableau et le place dans la zone des résultats de VOTRE page. C'est ce que vous voyez à l'écran.", box="Rien ne voyage plus : le JavaScript construit le tableau", msg="<table> … </table>   ← construit par script.js,\n                         placé dans votre page"),
    ]
    lis = "".join(f'<li><span class="n">{i+1}</span><span><strong>{E(x["title"])}</strong></span></li>' for i, x in enumerate(steps))
    th = "".join(f"<th>{E(x)}</th>" for x in cols)
    dbrows = "".join(f"<div>{E(' · '.join(str(v) for v in r))}</div>" for r in rows)
    return f"""<div class="card scene" data-scene>
<div class="stage">
 <div class="zone"><div class="zone-t">Votre ordinateur <em>le « front »</em></div>
  <div class="browser" data-node="page"><span class="own">à réaliser</span>
   <div class="bar"><i></i><i></i><i></i><span class="url">index.html</span></div>
   <div class="bbody"><div class="mrow"><div class="s-input"></div><div class="s-btn">Exécuter</div></div>
   <div class="s-result"><table class="t"><thead><tr>{th}</tr></thead><tbody></tbody></table></div></div>
   <div class="own-sub">votre page · HTML + CSS</div></div>
  <div class="prog" data-node="js"><b>js/script.js</b><small>programme JavaScript · fourni</small></div></div>
 <div class="wire"><span>réseau<br>Internet</span></div>
 <div class="zone back"><div class="zone-t">Le serveur <em>le « back »</em></div>
  <div class="prog" data-node="php"><b>Programme PHP</b><small>sur le serveur · fourni</small></div>
  <div class="db" data-node="db"><b>Base de données</b><small>{E(dblabel)}</small><div class="db-rows">{dbrows}</div></div></div>
 <div class="pk"></div>
</div>
<div class="msg"><div class="msg-h"><span class="msg-n">1</span><strong class="msg-title"></strong></div><p class="msg-t"></p>
 <div class="lbl msg-box"></div><pre class="msg-c"></pre>
 <p class="note">{E(c.get("note", "Exemple simplifié : les noms et le format exacts des messages peuvent différer légèrement de ceux du programme fourni."))}</p></div>
<ol class="steps">{lis}</ol>
<div class="controls"><button class="btn play">▶ Lire l'animation</button><button class="btn ghost prev">← Précédente</button><button class="btn ghost next">Suivante →</button></div>
<script type="application/json">{json.dumps(dict(steps=steps, sql=sql, rows=rows), ensure_ascii=False)}</script></div>"""

def _outline(t):
    # structure seulement : les noms, classes et attributs restent à écrire par l'étudiant
    return re.sub(r"<(\w+)\s[^>]*>", r"<\1 …>", t)

def lines_html(lines):
    return "".join(f'<div class="ln miss" data-req="{r}">{E(_outline(t))}</div>' for t, r in lines)

def builder(prefix, reqs, lines, warn=""):
    items = "".join(f'<li><label><input type="checkbox" data-req="{i}" data-msg="{q(m)}"><span>{t}</span></label></li>' for i, t, m in reqs)
    return f"""<div class="builder" data-prefix="{E(prefix)}" data-warn="{q(warn)}">
<div><ul class="reqs">{items}</ul>
<div class="controls"><button class="btn sm all">Tout cocher</button><button class="btn sm ghost none">Tout décocher</button></div></div>
<div><div class="skel">{lines_html(lines)}</div>
<div class="console"><header><span>Éléments</span><b>Console</b><span>Réseau</span></header><div class="out"></div></div></div></div>"""

def todo(id_, items):
    li = "".join(f'<li><label><input type="checkbox"><span>{t}</span></label></li>' for t in items)
    return f'<div><div><span class="chip">Avancement : <span class="pc"></span></span></div><div class="bar"><i></i></div><ul class="todo-list" id="{id_}">{li}</ul></div>'

def join_demo(fk, pk, L, R, lcols, rcols, lname, rname):
    def rows(data, cols, kidx):
        out = ""
        for r in data:
            tds = "".join(f"<td>{E(str(c))}</td>" for c in r)
            show = "".join(f"<td>{E(str(r[i]))}</td>" for i in cols)
            out += f'<tr data-k="{r[kidx]}" data-out="{q(show)}">{tds}</tr>'
        return out
    lh = "".join(f"<th>{c}</th>" for c in L[0])
    return None

def table_html(name, head, data, cols, kidx, attr):
    ths = "".join(f"<th>{E(h)}</th>" for h in head)
    rows = ""
    for r in data:
        tds = "".join(f"<td>{E(str(c))}</td>" for c in r)
        show = "".join(f"<td>{E(str(r[i]))}</td>" for i in cols)
        rows += f'<tr data-k="{r[kidx]}" data-out="{q(show)}">{tds}</tr>'
    return f'<div><div class="lbl">{E(name)}</div><table class="t" {attr}><thead><tr>{ths}</tr></thead><tbody>{rows}</tbody></table></div>'

def joindemo(fk, pk, lt, rt, outhead):
    oh = "".join(f"<th>{E(h)}</th>" for h in outhead)
    return f"""<div class="card joindemo" data-fk="{E(fk)}" data-pk="{E(pk)}">
<div class="grid2">{lt}{rt}</div>
<div style="margin-top:1rem"><div class="lbl">Résultat de la jointure</div>
<table class="t" data-out><thead><tr>{oh}</tr></thead><tbody></tbody></table></div>
<div class="controls"><button class="btn run">▶ Voir la jointure en action</button><span class="caption"> </span></div></div>"""

def schema(tables):
    out = ""
    for name, cols in tables:
        lis = ""
        for c, kind, note in cols:
            lis += f'<li class="{kind}"><span>{E(c)}</span><em>{E(note)}</em></li>'
        out += f'<div class="tbl"><h4>{E(name)}</h4><ul>{lis}</ul></div>'
    return f'<div class="schema">{out}</div>'

CSS_HINT = {"fixhead":"position, top… + un espace en haut du contenu (padding)","round":"border-radius","zebra":"tr:nth-child(even) et :hover","errbox":"border, background (sur la classe des messages)",
  "hoverbtn":":hover (sur le bouton)","borders":"border (sur td et th)","errred":"color","fixfoot":"position, bottom… + un espace en bas du contenu",
  "color":"background, color","size":"font-size, padding","zebra2":"tr:nth-child(even)"}

def csslab(rows_data, hdr, cols, msg, toggles):
    toggles = [(c, t, "/* À vous de l'écrire. Cherchez sur MDN : " + CSS_HINT.get(c, "la propriété qui produit cet effet") + " */") for c, t, _ in toggles]
    ths = "".join(f"<th>{c}</th>" for c in cols)
    trs = "".join("<tr>" + "".join(f"<td>{E(c)}</td>" for c in r) + "</tr>" for r in rows_data)
    tg = "".join(f'<label class="chk"><input type="checkbox" data-cls="{c}" data-css="{q(css)}"> <span>{E(t)}</span></label>' for c, t, css in toggles)
    return f"""<div class="lab"><div>
<div class="toggles">{tg}</div>
<pre class="csscode"></pre></div>
<div class="mini"><div class="scroll">
<div class="m-header">{E(hdr)}</div>
<div class="m-form"><input placeholder="requête…" aria-label="requête"><button>Exécuter</button></div>
<div class="m-err">{E(msg)}</div>
<table><thead><tr>{ths}</tr></thead><tbody>{trs}</tbody></table>
<div class="m-footer">© pied de page</div></div></div></div>"""

def deferdemo(mode=""):
    return f"""<div class="card deferdemo" data-mode="{mode}"><div class="defer-stage">
<label class="switch"><input type="checkbox"> Ajouter l'attribut <code>defer</code></label>
<div class="timeline"><div class="cursor"></div></div>
<p class="caption">&nbsp;</p>
<div class="console"><header><b>Console</b></header><div class="out"></div></div>
<div class="controls"><button class="btn ghost play">↻ Rejouer</button></div></div></div>"""

def qdemo(opts):
    return f"""<div class="card qdemo"><span class="lbl">Ce que voit l'utilisateur</span>
<select aria-label="Choix de requête"></select>
<div class="qflow"><div><span class="lbl">Requête envoyée (invisible)</span><pre class="qsql" style="margin-top:.4rem"></pre></div><div class="arrow">➜</div><div class="qres"></div></div>
<script type="application/json">{json.dumps(opts, ensure_ascii=False)}</script></div>"""

def hero(kicker, title, lead, chips, extra=""):
    c = "".join(f'<span class="chip">{t}</span>' for t in chips)
    return f'<div class="wrap hero"><div class="kicker">{kicker}</div><h1>{title}</h1><p class="lead">{lead}</p><div class="chips">{c}</div>{extra}</div>'

# ------------------------------------------------------------------ TP pages
TPS = {
 "pokemons": dict(
   file="tp-pokemons.html", name="Ligue Pokémon", emoji="", prefix="Pokémons", db="prodrigu · Pokémons", dir="pokemons", url="https://prodrigu.lpmiaw.univ-lr.fr/ISI/pokemons/public/api/query",
   pdf="sujets/sujet-pokemons.pdf", who="le responsable de la ligue", who_a="au responsable de la ligue", test="SELECT * FROM pok_dresseurs",
   tables=[("pok_especes", [("id","pk","clé"),("nom","",""),("type1","",""),("type2","","NULL si 1 seul type"),("pv_base","",""),("attaque_base","","")]),
           ("pok_dresseurs", [("id","pk","clé"),("nom","",""),("ville","",""),("badges","","")]),
           ("pok_pokemons", [("id","pk","clé"),("surnom","",""),("niveau","",""),("espece_id","fk","→ pok_especes.id"),("dresseur_id","fk","→ pok_dresseurs.id")]),
           ("pok_combats", [("id","pk","clé"),("vainqueur_id","fk","→ pok_pokemons.id"),("perdant_id","fk","→ pok_pokemons.id"),("date_combat","","")])],
   counts="12 espèces, 4 dresseurs, 9 Pokémons et leurs combats",
   join=dict(fk="pok_pokemons.espece_id", pk="pok_especes.id", sql="JOIN pok_especes ON pok_especes.id = pok_pokemons.espece_id",
      L=("pok_pokemons", ["id","surnom","niveau","espece_id"], [(1,"Sparky",12,3),(2,"Flamme",20,1),(3,"Bulle",15,2)], [1,2], 3),
      R=("pok_especes", ["id","nom","type1"], [(1,"Salamèche","Feu"),(2,"Carapuce","Eau"),(3,"Pikachu","Électrik")], [1,2], 0),
      out=["surnom","niveau","nom (espèce)","type1"]),
   reqs=[("defer","Script lié dans le <code>&lt;head&gt;</code> avec <code>defer</code>","Script non lié correctement (attribut defer manquant dans le head)"),
         ("header","Un <code>&lt;header&gt;</code>, enfant direct de <code>&lt;body&gt;</code>","Balise <header> introuvable"),
         ("main","Un <code>&lt;main&gt;</code>, enfant direct de <code>&lt;body&gt;</code>","Balise <main> introuvable"),
         ("aside","Un <code>&lt;aside class=\"messagesErreur\"&gt;</code> vide, enfant direct de <code>&lt;body&gt;</code>","Élément introuvable : aside.messagesErreur"),
         ("footer","Un <code>&lt;footer&gt;</code>, enfant direct de <code>&lt;body&gt;</code>","Balise <footer> introuvable"),
         ("recherche","Dans <code>main</code> : <code>&lt;section id=\"recherche\"&gt;</code>","Élément introuvable : section#recherche"),
         ("form","Dans cette section : un <code>&lt;form class=\"formulaireRequete\"&gt;</code>","Élément introuvable : form.formulaireRequete"),
         ("input","Dans le formulaire : un champ texte avec <code>name=\"requeteSQL\"</code>","Champ introuvable : [name=requeteSQL]"),
         ("button","Dans le formulaire : <code>&lt;button type=\"submit\"&gt;</code>","Bouton d'envoi introuvable : button[type=submit]"),
         ("resultats","Dans <code>main</code> : <code>&lt;section id=\"resultats\"&gt;</code> (vide !)","Élément introuvable : section#resultats")],
   lines=[("<head>","defer"),('  <script src="js/script.js" defer></script>',"defer"),("</head>","defer"),("<body>",""),
          ("  <header> … </header>","header"),("  <main>","main"),('    <section id="recherche">',"main recherche"),
          ('      <form class="formulaireRequete">',"main recherche form"),('        <input type="text" name="requeteSQL">',"main recherche form input"),
          ('        <button type="submit">Exécuter</button>',"main recherche form button"),("      </form>","main recherche form"),("    </section>","main recherche"),
          ('    <section id="resultats"></section>',"main resultats"),("  </main>","main"),
          ('  <aside class="messagesErreur"></aside>',"aside"),("  <footer> … </footer>","footer"),("</body>","")],
   css=dict(hdr=" Ligue Pokémon", cols=["Nom","Type","PV"], msg="Erreur : table inconnue",
      rows=[("Pikachu","Électrik","35"),("Salamèche","Feu","39"),("Carapuce","Eau","44"),("Bulbizarre","Plante","45"),("Roucool","Vol","40"),("Rattata","Normal","30"),("Abra","Psy","25"),("Machoc","Combat","70"),("Nidoran","Poison","46"),("Évoli","Normal","55"),("Ronflex","Normal","160"),("Mewtwo","Psy","106")],
      toggles=[("fixhead","En-tête fixé en haut (reste visible quand on défile)","header {\n  position: fixed;\n  top: 0; left: 0; right: 0;\n}\nmain { padding-top: 4rem; /* ne pas cacher le début ! */ }"),
               ("round","Champ de saisie et bouton à coins arrondis","input, button {\n  border-radius: 14px;\n}"),
               ("zebra","Lignes alternées + ligne survolée en évidence","tbody tr:nth-child(even) { background: #eef0ff; }\ntbody tr:hover { background: #ffe9a8; }"),
               ("errbox","Messages d'erreur dans un encadré (bordure + fond différents)",".messagesErreur {\n  border: 2px solid #dc2626;\n  background: #fee2e2;\n}")]),
   qopts=[dict(label="Voir tous les dresseurs (exemple du sujet)", sql="SELECT * FROM pok_dresseurs", kind="ok", res="✔ Le serveur renvoie les lignes en JSON → le JS construit le tableau dans <code>#resultats</code>."),
          dict(label="Une table qui n'existe pas", sql="SELECT * FROM pok_inconnue", kind="err", res="✖ La base refuse → le message d'erreur s'écrit dans <code>aside.messagesErreur</code>."),
          dict(label="Tentative de suppression", sql="DELETE FROM pok_dresseurs", kind="err", res="✖ Le serveur refuse (modification interdite) → message dans <code>aside.messagesErreur</code>.")],
   plus=["Ajouter d'autres requêtes : les Pokémons d'un dresseur donné, les espèces qu'aucun dresseur ne possède, le nombre total de badges des dresseurs de chaque ville.",
         "Regrouper les choix de la liste par thème (espèces, dresseurs, Pokémons).",
         "Vérifier votre page avec le validateur HTML du W3C : <a href=\"https://validator.w3.org/\">validator.w3.org</a>."],
   dd=dict(wheres="Espèces de type Feu"), ),
 "autoecole": dict(
   file="tp-autoecole.html", name="Auto-école", emoji="", prefix="Auto-école", db="prodrigu · auto-école", dir="autoecole", url="https://prodrigu.lpmiaw.univ-lr.fr/ISI/autoecole/public/api/query",
   pdf="sujets/sujet-autoecole.pdf", who="la secrétaire de l'auto-école", who_a="à la secrétaire de l'auto-école", test="SELECT * FROM moniteurs",
   tables=[("eleves", [("id","pk","clé"),("nom","",""),("prenom","",""),("ville","",""),("adresse","","")]),
           ("moniteurs", [("id","pk","clé"),("nom","",""),("prenom","","")]),
           ("cours", [("eleve","fk","→ eleves.id"),("moniteur","fk","→ moniteurs.id"),("date","",""),("heure","",""),("duree","","en minutes")])],
   counts="50 élèves, 3 moniteurs et 80 cours de conduite",
   join=dict(fk="cours.eleve", pk="eleves.id", sql="JOIN eleves ON eleves.id = cours.eleve",
      L=("cours", ["eleve","moniteur","date","duree"], [(2,1,"02/03",60),(1,3,"03/03",90),(2,2,"05/03",60)], [2,3], 0),
      R=("eleves", ["id","nom","prenom","ville"], [(1,"Martin","Léa","Angers"),(2,"Durand","Hugo","La Rochelle")], [1,2], 0),
      out=["date","duree","nom","prenom"]),
   reqs=[("defer","Script lié dans le <code>&lt;head&gt;</code> avec <code>defer</code>","Script non lié correctement (attribut defer manquant dans le head)"),
         ("header","Un <code>&lt;header&gt;</code>, enfant direct de <code>&lt;body&gt;</code>","Balise <header> introuvable"),
         ("main","Un <code>&lt;main&gt;</code>, enfant direct de <code>&lt;body&gt;</code>","Balise <main> introuvable"),
         ("footer","Un <code>&lt;footer&gt;</code>, enfant direct de <code>&lt;body&gt;</code>","Balise <footer> introuvable"),
         ("saisie","Dans <code>main</code> : <code>&lt;section class=\"saisieRequete\"&gt;</code>","Élément introuvable : section.saisieRequete"),
         ("form","Dans cette section : <code>&lt;form id=\"formRequete\"&gt;</code>","Élément introuvable : form#formRequete"),
         ("input","Dans le formulaire : un champ texte avec <code>name=\"requete\"</code>","Champ introuvable : [name=requete]"),
         ("button","Dans le formulaire : <code>&lt;button type=\"submit\"&gt;</code>","Bouton d'envoi introuvable : button[type=submit]"),
         ("err","Dans <code>main</code> : <code>&lt;section class=\"affichageDesErreurs\"&gt;</code> (vide !)","Élément introuvable : section.affichageDesErreurs"),
         ("bd","Dans <code>main</code> : <code>&lt;section class=\"affichageBD\"&gt;</code> (vide !)","Élément introuvable : section.affichageBD")],
   lines=[("<head>","defer"),('  <script src="js/script.js" defer></script>',"defer"),("</head>","defer"),("<body>",""),
          ("  <header> … </header>","header"),("  <main>","main"),('    <section class="saisieRequete">',"main saisie"),
          ('      <form id="formRequete">',"main saisie form"),('        <input type="text" name="requete">',"main saisie form input"),
          ('        <button type="submit">Exécuter</button>',"main saisie form button"),("      </form>","main saisie form"),("    </section>","main saisie"),
          ('    <section class="affichageDesErreurs"></section>',"main err"),('    <section class="affichageBD"></section>',"main bd"),("  </main>","main"),
          ("  <footer> … </footer>","footer"),("</body>","")],
   css=dict(hdr=" Auto-école", cols=["Élève","Ville","Durée"], msg="Erreur : table inconnue",
      rows=[("Léa Martin","Angers","60"),("Hugo Durand","La Rochelle","90"),("Inès Petit","Niort","60"),("Tom Roux","Angers","120"),("Zoé Blanc","Rochefort","60"),("Noah Faure","La Rochelle","90"),("Lina Morel","Niort","60"),("Eli Girard","Angers","60"),("Mia Bonnet","Surgères","90"),("Léo Dupont","La Rochelle","60"),("Ana Lopez","Angers","120"),("Max Simon","Niort","60")],
      toggles=[("hoverbtn","Le bouton d'envoi change d'apparence au survol","button:hover {\n  background: #4f46e5;\n  color: white;\n}"),
               ("borders","Les cellules du tableau ont des bordures visibles",".affichageBD td, .affichageBD th {\n  border: 1px solid #888;\n}"),
               ("errred","Les messages d'erreur s'affichent en rouge",".affichageDesErreurs {\n  color: red;\n}"),
               ("fixfoot","Pied de page fixé en bas (sans cacher la fin du tableau)","footer {\n  position: fixed;\n  bottom: 0; left: 0; right: 0;\n}\nmain { padding-bottom: 3rem; /* ne pas cacher la fin ! */ }")]),
   qopts=[dict(label="Voir tous les moniteurs (exemple du sujet)", sql="SELECT * FROM moniteurs", kind="ok", res="✔ Le serveur renvoie les lignes en JSON → le JS construit le tableau dans <code>.affichageBD</code>."),
          dict(label="Une table qui n'existe pas", sql="SELECT * FROM table_inconnue", kind="err", res="✖ La base refuse → le message d'erreur s'écrit dans <code>.affichageDesErreurs</code>."),
          dict(label="Tentative de suppression", sql="DELETE FROM eleves", kind="err", res="✖ Le serveur refuse (modification interdite) → message dans <code>.affichageDesErreurs</code>.")],
   plus=["Ajouter d'autres requêtes : les cours d'un moniteur donné, les élèves qui n'ont encore suivi aucun cours, le nombre d'heures de conduite de chaque élève.",
         "Regrouper les choix de la liste par thème (élèves, moniteurs, cours).",
         "Vérifier votre page avec le validateur HTML du W3C : <a href=\"https://validator.w3.org/\">validator.w3.org</a>."]),
}


STEPS = {
 "pokemons": dict(
   idx=("recherche","formulaireRequete","requeteSQL"), direct=["header","main","aside","footer"],
   pas=[("Le squelette de la page", "Dans <code>index.html</code>, écrivez la structure de base : <code>&lt;!DOCTYPE html&gt;</code>, puis <code>html</code> (avec <code>lang=\"fr\"</code>), <code>head</code> (avec <code>meta charset</code> et <code>title</code>) et <code>body</code>.", "Dans VS Code : tapez <code>!</code> puis la touche <span class=\"kbd\">Tab</span>. Le squelette s'écrit tout seul."),
        ("Les quatre blocs du <code>body</code>", "Ajoutez, <strong>directement dans <code>body</code></strong>, dans cet ordre : un <code>header</code>, un <code>main</code>, un <code>aside</code> et un <code>footer</code>. Donnez à l'<code>aside</code> la classe <code>messagesErreur</code> et laissez-le <strong>vide</strong>.", "Une classe s'écrit dans la balise ouvrante : <code>&lt;aside class=\"…\"&gt;</code>."),
        ("Les deux sections de <code>main</code>", "Dans <code>main</code>, placez deux <code>section</code> : l'une avec <code>id=\"recherche\"</code>, l'autre avec <code>id=\"resultats\"</code>. La seconde reste <strong>vide</strong> : c'est le programme qui y mettra le tableau.", None),
        ("Le formulaire dans « recherche »", "Dans la section <code>recherche</code>, créez un <code>form</code> de classe <code>formulaireRequete</code>. Dedans : un champ texte avec <code>name=\"requeteSQL\"</code> et un bouton <code>type=\"submit\"</code>.", "<code>name</code> et <code>id</code> sont deux choses différentes : ici, le sujet demande bien un attribut <strong>name</strong>."),
        ("Lier le script", "Dans le <code>head</code>, ajoutez une balise <code>script</code> qui charge <code>js/script.js</code>, avec l'attribut <code>defer</code>. Sans <code>defer</code>, rien ne marche (voir plus bas).", None),
        ("Tester", "<strong>Ouvrez votre page dans le navigateur</strong>, au choix :<br><strong>• Façon 1, la plus simple : directement dans Firefox.</strong> Double-cliquez sur le fichier <code>index.html</code> (ou clic droit → <em>Ouvrir avec</em> → <em>Firefox</em>). Après chaque modification : enregistrez (<span class=\"kbd\">Ctrl</span>+<span class=\"kbd\">S</span>), puis rechargez la page (<span class=\"kbd\">F5</span>).<br><strong>• Façon 2 : avec [[Live Server]], dans VS Code.</strong> Cliquez sur le bouton <strong>« Go Live »</strong>, tout en bas à droite de la fenêtre de VS Code (dans la barre de couleur). Ou : clic droit sur <code>index.html</code> → <em>Open with Live Server</em>. La page se recharge toute seule à chaque enregistrement. Pas de bouton « Go Live » ? L'extension n'est pas installée : utilisez la façon 1.<br><br>Puis ouvrez la <strong>console</strong> (<span class=\"kbd\">F12</span>, onglet <em>Console</em>) : <strong>aucune erreur rouge = c'est bon.</strong> Sinon, la console vous dit ce qui manque.", None)],
   pits=["Écrire <code>Recherche</code> au lieu de <code>recherche</code> : les <strong>majuscules comptent</strong>.", "Mettre <code>header</code> <em>dans</em> <code>main</code> : il doit être enfant <strong>direct</strong> de <code>body</code>.", "Oublier <code>defer</code>, ou écrire le chemin <code>script.js</code> au lieu de <code>js/script.js</code>.", "Écrire du texte dans <code>resultats</code> ou dans l'<code>aside</code> : ils doivent rester <strong>vides</strong>.", "Modifier le fichier mais ne pas recharger la page (<span class=\"kbd\">F5</span>)."]),
 "autoecole": dict(
   idx=("formRequete","saisieRequete","requete"), direct=["header","main","footer"],
   pas=[("Le squelette de la page", "Dans <code>index.html</code>, écrivez la structure de base : <code>&lt;!DOCTYPE html&gt;</code>, puis <code>html</code> (avec <code>lang=\"fr\"</code>), <code>head</code> (avec <code>meta charset</code> et <code>title</code>) et <code>body</code>.", "Dans VS Code : tapez <code>!</code> puis la touche <span class=\"kbd\">Tab</span>. Le squelette s'écrit tout seul."),
        ("Les trois blocs du <code>body</code>", "Ajoutez, <strong>directement dans <code>body</code></strong>, dans cet ordre : un <code>header</code>, un <code>main</code> et un <code>footer</code>.", None),
        ("Les trois sections de <code>main</code>", "Dans <code>main</code>, placez trois <code>section</code> : une avec la classe <code>saisieRequete</code> (le formulaire), une avec la classe <code>affichageDesErreurs</code>, une avec la classe <code>affichageBD</code>. Les deux dernières restent <strong>vides</strong>.", "Une classe s'écrit dans la balise ouvrante : <code>&lt;section class=\"…\"&gt;</code>."),
        ("Le formulaire dans « saisieRequete »", "Dans la section <code>saisieRequete</code>, créez un <code>form</code> avec <code>id=\"formRequete\"</code>. Dedans : un champ texte avec <code>name=\"requete\"</code> et un bouton <code>type=\"submit\"</code>.", "Ici le formulaire a un <strong>id</strong> et le champ un <strong>name</strong> : ce ne sont pas les mêmes attributs."),
        ("Lier le script", "Dans le <code>head</code>, ajoutez une balise <code>script</code> qui charge <code>js/script.js</code>, avec l'attribut <code>defer</code>. Sans <code>defer</code>, rien ne marche (voir plus bas).", None),
        ("Tester", "<strong>Ouvrez votre page dans le navigateur</strong>, au choix :<br><strong>• Façon 1, la plus simple : directement dans Firefox.</strong> Double-cliquez sur le fichier <code>index.html</code> (ou clic droit → <em>Ouvrir avec</em> → <em>Firefox</em>). Après chaque modification : enregistrez (<span class=\"kbd\">Ctrl</span>+<span class=\"kbd\">S</span>), puis rechargez la page (<span class=\"kbd\">F5</span>).<br><strong>• Façon 2 : avec [[Live Server]], dans VS Code.</strong> Cliquez sur le bouton <strong>« Go Live »</strong>, tout en bas à droite de la fenêtre de VS Code (dans la barre de couleur). Ou : clic droit sur <code>index.html</code> → <em>Open with Live Server</em>. La page se recharge toute seule à chaque enregistrement. Pas de bouton « Go Live » ? L'extension n'est pas installée : utilisez la façon 1.<br><br>Puis ouvrez la <strong>console</strong> (<span class=\"kbd\">F12</span>, onglet <em>Console</em>) : <strong>aucune erreur rouge = c'est bon.</strong> Sinon, la console vous dit ce qui manque.", None)],
   pits=["Écrire <code>affichageBD</code> en minuscules : les <strong>majuscules comptent</strong>.", "Confondre <code>id</code> et <code>class</code> : le formulaire a un <strong>id</strong>, les sections ont une <strong>classe</strong>.", "Oublier <code>defer</code>, ou écrire le chemin <code>script.js</code> au lieu de <code>js/script.js</code>.", "Écrire du texte dans les sections d'erreurs ou de résultats : elles doivent rester <strong>vides</strong>.", "Modifier le fichier mais ne pas recharger la page (<span class=\"kbd\">F5</span>)."]),
}

def tp_page(key, t):
    j = t["join"]; st = STEPS[key]
    ln, rn = j["L"][0], j["R"][0]
    lt = table_html(ln, j["L"][1], j["L"][2], j["L"][3], j["L"][4], "data-l")
    rt = table_html(rn, j["R"][1], j["R"][2], j["R"][3], j["R"][4], "data-r")
    labelsEx = "Espèces de type Feu" if key == "pokemons" else "Élèves habitant Angers"
    ex_id, ex_class, ex_name = st["idx"]
    direct = "".join(f'<div class="d1 y">&lt;{d}&gt; <span style="color:var(--ok)">← enfant direct de body ✔</span></div>' + ('<div class="d2">&lt;section&gt; … ← enfant de main (pas de body)</div>' if d == "main" else "") for d in st["direct"])
    title = "Interface web d'une ligue Pokémon" if key == "pokemons" else "Interface web d'une auto-école"
    body = f"""
{hero("TP · Introduction aux Systèmes Informatiques", title,
 f"Votre mission : construire <strong>la page web</strong> qui permet {t['who_a']} d'écrire une requête SQL, de l'exécuter et de lire le résultat dans un tableau. Ce guide vous explique <strong>chaque étape</strong>, avec des schémas animés. Vous n'avez rien à savoir avant de commencer.",
 ["≈ 90 minutes", "HTML · CSS · console", "Page à créer : index.html"], f'<p style="margin-top:1.2rem"><a class="btn" href="#mission">Commencer</a> <a class="btn ghost" href="{t["pdf"]}">Sujet officiel (PDF)</a></p>')}
<div class="wrap layout">
<aside class="side"><b>Sommaire</b><a href="#mission">1 · Mission</a><a href="#archi">2 · Comment ça marche</a><a href="#bdd">3 · Base de données</a><a href="#fichiers">4 · Préparer le dossier</a><a href="#html">5 · La page HTML <span class="t">30′</span></a><a href="#console">6 · Console <span class="t">15′</span></a><a href="#css">7 · CSS <span class="t">25′</span></a><a href="#liste">8 · Liste déroulante <span class="t">20′</span></a><a href="#plus">9 · Aller plus loin</a><a href="#lexique">Lexique</a></aside>
<main>

<section class="step rv" id="mission"><span class="stepno">Étape 1</span><h2>Votre mission</h2>
<p class="lead">Le reste du site est <strong>déjà fait et installé sur le serveur</strong> : un programme [[JavaScript]] et des programmes [[PHP]] qui interrogent la [[base de données]]. Vous <strong>ne modifiez aucun de ces programmes</strong>. Vous créez seulement la page : le fichier <code>index.html</code> et sa feuille de style.</p>
<div class="callout ok"><p><strong>Pourquoi ce TP ?</strong> Chaque site que vous utilisez (réseaux sociaux, ENT, boutiques en ligne) fonctionne comme celui-ci : <strong>une page dans votre navigateur, un serveur, une base de données</strong>. En construisant la page, vous comprenez comment ces trois éléments se parlent. Vous apprenez aussi trois habitudes utiles dans tous vos futurs cours d'informatique : <strong>suivre un cahier des charges à la lettre</strong>, <strong>lire un message d'erreur</strong> et <strong>trouver seul(e) la cause d'un bug</strong>.</p></div>
<div class="callout err"><p><strong>La règle à retenir.</strong> Le programme JavaScript cherche dans votre page des éléments précis, avec des noms précis (des [[id|identifiants]], des [[classe|classes]], des [[balise|balises]]). Si <strong>un seul</strong> est absent ou mal écrit, il ne trouve pas ce qu'il cherche et <strong>refuse de démarrer</strong>. Votre travail : suivre le cahier des charges à la lettre.</p></div>
<div class="callout info"><p><strong>Comment utiliser ce guide ?</strong> Lisez de haut en bas, dans l'ordre. Les mots soulignés en pointillés ont une définition (passez la souris dessus). Les cases à cocher servent à suivre votre avancement : elles restent enregistrées dans votre navigateur. Toutes les définitions sont aussi en bas, dans le <a href="#lexique">lexique</a>.</p></div>
<h3>À la fin de la séance, vous saurez</h3>
<ul><li>structurer une page [[HTML]] avec <code>header</code>, <code>main</code>, <code>section</code>, <code>footer</code> ;</li>
<li>respecter un cahier des charges pour qu'un programme JavaScript puisse dialoguer avec votre page ;</li>
<li>lier un script à une page avec l'attribut [[defer]] ;</li>
<li>utiliser la [[console]] du navigateur pour comprendre et corriger les erreurs ;</li>
<li>mettre en forme une page avec une feuille de style [[CSS]].</li></ul>
<h3>Votre plan de séance</h3>
<div class="plan"><div style="flex:30;background:#2447c9">Page HTML · 30′</div><div style="flex:15;background:#177a45">Console · 15′</div><div style="flex:25;background:#d9381e">CSS · 25′</div><div style="flex:20;background:#9a5b00">Liste · 20′</div></div>
</section>

<section class="step rv" id="archi"><span class="stepno">Étape 2</span><h2>Comment ça marche : le chemin d'une requête</h2>
<p class="lead">Le site est coupé en deux : le [[front]] (dans votre navigateur : votre page + le JavaScript) et le [[back]] (sur un [[serveur]] : PHP + base de données). Ils s'échangent des messages par [[HTTP]], dans un format appelé [[JSON]]. Regardez le trajet d'une requête, ou cliquez sur une étape pour la voir seule.</p>
{flow(key, t['db'])}
<div class="callout info"><p><strong>Une analogie : le restaurant.</strong> Vous (l'utilisateur) passez commande sur <strong>votre page</strong> (le menu). Le <strong>JavaScript</strong> est le serveur de salle : il note la commande et la porte en cuisine. Le <strong>PHP</strong> est le cuisinier : il va chercher les ingrédients dans la <strong>base de données</strong> (le garde-manger), prépare le plat (JSON) et le renvoie. Le JavaScript le dépose enfin dans votre assiette : le tableau de résultats. <em>Vous, vous dessinez le menu et l'assiette.</em></p></div></section>

<section class="step rv" id="bdd"><span class="stepno">Étape 3</span><h2>La base de données</h2>
<p class="lead">{t['counts'][0].upper()+t['counts'][1:]}. Chaque [[table]] ressemble à une feuille de tableur : des colonnes, une ligne par élément. Une colonne marquée <strong>clé</strong> identifie la ligne ([[clé primaire]]) ; une colonne marquée <strong>lien</strong> pointe vers une autre table ([[clé étrangère]]).</p>
{schema(t['tables'])}
<h3>Relier deux tables : la jointure</h3>
<p>Quand une information est dans une autre table, on les relie avec une [[jointure]] : <code>{E(j['sql'])}</code>. Lancez l'animation pour voir ce que fait le serveur, ligne par ligne. <em>(Données d'exemple simplifiées.)</em></p>
{joindemo(j['fk'], j['pk'], lt, rt, j['out'])}
</section>

<section class="step rv" id="fichiers"><span class="stepno">Étape 4</span><h2>Préparer votre dossier de travail</h2>
<p class="lead">Vous recevez <strong>uniquement le programme JavaScript</strong>. Tout le reste est à créer, avec <em>exactement</em> cette arborescence (mêmes noms de dossiers et de fichiers).</p>
<div class="card"><div class="tree"><div class="f">{t['dir']}/</div><div class="f">├── index.html <span class="todo">← à créer (votre page)</span></div><div class="f">├── css/</div><div class="f">│   └── style.css <span class="todo">← à créer (étape 7)</span></div><div class="f">└── js/</div><div class="f">&nbsp;&nbsp;&nbsp;&nbsp;└── script.js <span class="given">← fourni, à ne pas modifier</span></div></div></div>
{pas([("Créer le dossier", f"Sur votre ordinateur, créez un dossier nommé <code>{t['dir']}</code>. Ouvrez-le dans VS Code (<em>Fichier → Ouvrir le dossier</em>).", None),
      ("Créer les sous-dossiers", "Dans VS Code, clic droit dans l'explorateur → <em>Nouveau dossier</em> : créez <code>css</code> et <code>js</code>.", None),
      ("Placer le script fourni", "Copiez le fichier <code>script.js</code> reçu dans le dossier <code>js</code>. Ne l'ouvrez pas pour le modifier : il est déjà complet.", None),
      ("Créer les deux autres fichiers", "Créez <code>index.html</code> à la racine du dossier, et <code>style.css</code> dans <code>css</code> (vide pour l'instant).", "Si vous voyez <code>index.html.txt</code> : l'extension est cachée par votre système. Renommez le fichier pour retirer le <code>.txt</code>.")])}
<p>Les programmes PHP et la base sont déjà sur le serveur : le script les contacte à <code>{E(t['url'])}</code>. Pour tester, ouvrez <code>index.html</code> avec [[Live Server]] (clic droit sur le fichier → <em>Open with Live Server</em>) ou directement dans votre navigateur.</p></section>

<section class="step rv" id="html"><span class="stepno">Étape 5</span><h2>La page <code>index.html</code> <span class="badge">≈ 30 min</span></h2>
<p class="lead">C'est l'étape la plus importante : si la page n'est pas conforme, rien ne marchera ensuite. Prenez le temps de lire les trois notions, puis suivez le pas à pas.</p>
<h3>Notion 1 : anatomie d'une balise</h3>
<p>Une page HTML est faite de [[balise|balises]] emboîtées. Chacune peut porter des [[attribut|attributs]] qui la précisent.</p>
{anat_html()}
<h3>Notion 2 : <code>id</code>, <code>class</code> ou <code>name</code> ?</h3>
<p>Trois attributs, trois rôles. Le cahier des charges vous dit toujours lequel utiliser : <strong>lisez-le attentivement</strong>.</p>
<table class="t"><thead><tr><th>Attribut</th><th>À quoi ça sert ?</th><th>Exemple de ce TP</th><th>En CSS</th></tr></thead><tbody>
<tr><td><code>id</code></td><td>Nom <strong>unique</strong> (une seule fois par page)</td><td><code>id="{ex_id}"</code></td><td><code>#{ex_id}</code></td></tr>
<tr><td><code>class</code></td><td>Nom <strong>réutilisable</strong> (plusieurs éléments possibles)</td><td><code>class="{ex_class}"</code></td><td><code>.{ex_class}</code></td></tr>
<tr><td><code>name</code></td><td>Nom d'un <strong>champ de formulaire</strong></td><td><code>name="{ex_name}"</code></td><td>—</td></tr></tbody></table>
<h3>Notion 3 : « enfant direct »</h3>
<p>Le sujet demande que certains éléments soient des [[enfant direct|enfants directs]] de <code>&lt;body&gt;</code> : ils doivent être posés <em>directement</em> dans <code>body</code>, pas à l'intérieur d'un autre bloc.</p>
<div class="treeview">&lt;body&gt;{direct}<div class="d1 n">&lt;header&gt; placé DANS &lt;main&gt; ✖ interdit</div></div>
<h3>Pas à pas</h3>
{pas(st['pas'])}
<h3>Vérifiez avec le cahier des charges</h3>
<p>Cochez chaque exigence quand elle est faite. La ligne correspondante du squelette HTML « se construit » à droite, et la console vous dit ce qui manque, exactement comme le fera le vrai programme. <strong>Un seul élément absent ou mal nommé, et il refuse de démarrer.</strong></p>
{builder(t['prefix'], t['reqs'], t['lines'])}
{box("pit", "<ul>" + "".join(f"<li>{x}</li>" for x in st['pits']) + "</ul>")}
<h3>Pourquoi <code>defer</code> ?</h3>
<p>Le navigateur lit votre page <strong>de haut en bas</strong>. Un script placé dans le <code>&lt;head&gt;</code> s'exécute donc <em>avant</em> d'avoir lu le <code>&lt;body&gt;</code> : il ne trouve aucun élément. L'attribut [[defer]] dit : « attends que toute la page soit chargée ». Activez et désactivez-le pour voir la différence :</p>
{deferdemo()}
</section>

<section class="step rv" id="console"><span class="stepno">Étape 6</span><h2>Tester et corriger avec la console <span class="badge">≈ 15 min</span></h2>
<p class="lead">Le programme JavaScript vérifie votre page dès son chargement et écrit son diagnostic dans la [[console]] du navigateur. C'est votre <strong>premier réflexe</strong> quand ça ne marche pas : avant d'appeler quelqu'un, regardez la console.</p>
<div class="card" data-tabs><div class="tabs"><button class="on">1 · Ouvrir</button><button>2 · Lire les messages</button><button>3 · Tester une requête</button><button>4 · Onglet Réseau</button></div>
<div class="pane on"><p>Ouvrez votre page dans Firefox ou Chrome, puis appuyez sur <span class="kbd">F12</span> (ou <span class="kbd">Ctrl</span>+<span class="kbd">Maj</span>+<span class="kbd">I</span> ; sur Mac <span class="kbd">Cmd</span>+<span class="kbd">Option</span>+<span class="kbd">I</span>). Cliquez sur l'onglet <strong>Console</strong>, puis rechargez la page (<span class="kbd">F5</span>) : la vérification a lieu au chargement, il faut donc la relancer avec la console ouverte.</p></div>
<div class="pane"><p>Les messages du programme commencent tous par <code>[{E(t['prefix'])}]</code>. Les erreurs sont en <span style="color:var(--err);font-weight:700">rouge</span>, les avertissements en <span style="color:var(--warn);font-weight:700">jaune</span>. Lisez le <strong>premier</strong> message rouge : il vous dit quel élément manque. Corrigez, enregistrez, rechargez, recommencez. Exemple de ce que vous pourriez voir :</p>
<div class="console"><header><b>Console</b></header><div class="out"><span class="e">✖ [{E(t['prefix'])}] {E(t['reqs'][3][2])}</span><span class="w">⚠ [{E(t['prefix'])}] Le programme refuse de démarrer.</span></div></div></div>
<div class="pane"><p>Saisissez une requête simple, par exemple <code>{E(t['test'])}</code>, puis une requête <em>fausse</em> pour vérifier que le message d'erreur s'affiche bien. Voici ce qui doit se passer :</p>{qdemo(t['qopts'])}</div>
<div class="pane"><p><strong>Pour les curieux.</strong> L'onglet <strong>Réseau</strong> (<em>Network</em>) montre chaque requête envoyée au serveur. Cliquez sur la ligne <code>query</code> après avoir exécuté une requête : vous y voyez la méthode (<code>POST</code>), le code de réponse (<code>200</code> = tout va bien, <code>400</code> ou <code>403</code> = erreur ou refus), et le [[JSON]] renvoyé.</p>
<div class="console"><header><span>Console</span><b>Réseau</b></header><div class="out"><span class="g">POST&nbsp; query&nbsp;&nbsp; 200&nbsp; application/json</span><span class="e">POST&nbsp; query&nbsp;&nbsp; 400&nbsp; application/json</span><span class="e">POST&nbsp; query&nbsp;&nbsp; 403&nbsp; application/json</span></div></div></div></div>
{box("expect", "<p>Page conforme : <strong>aucun message rouge</strong> dans la console. Quand vous exécutez une requête correcte, un tableau apparaît ; quand elle est fausse, un message d'erreur apparaît dans la zone prévue.</p>")}
{stuck()}
</section>

<section class="step rv" id="css"><span class="stepno">Étape 7</span><h2>Mise en forme <span class="badge">≈ 25 min</span></h2>
<p class="lead">Le [[CSS]] décrit l'apparence de la page. <strong>Le style est libre</strong> (couleurs, polices, mise en page), mais le sujet impose quatre contraintes. Le tableau de résultats n'est pas dans votre HTML (le programme le crée), mais vous pouvez le styler quand même.</p>
<h3>Comment s'écrit une règle CSS</h3>
{css_anat()}
<p>Pour viser un élément par son <code>id</code> on écrit <code>#nom</code>, par sa classe <code>.nom</code>, par sa balise simplement <code>nom</code>.</p>
{pas([("Créer et lier la feuille de style", "Dans le <code>head</code> de <code>index.html</code>, ajoutez une balise <code>link</code> qui relie la feuille <code>css/style.css</code> (cherchez <em>link rel stylesheet</em> sur MDN).", "Pour vérifier que le lien marche, écrivez dans <code>style.css</code> : <code>body { background: lightyellow; }</code>. Si le fond change, c'est bon (vous pouvez ensuite effacer cette ligne)."),
      ("Ajouter les contraintes une par une", "Écrivez le CSS d'une contrainte, enregistrez, rechargez, vérifiez. Puis passez à la suivante. Ne faites pas tout d'un coup.", None),
      ("Observer, puis écrire", "La maquette ci-dessous montre l'effet de chaque contrainte et le CSS associé. Cochez pour voir, <strong>faites défiler la maquette</strong>, puis écrivez votre propre version.", None)])}
{csslab(t['css']['rows'], t['css']['hdr'], t['css']['cols'], t['css']['msg'], t['css']['toggles'])}
{box("pit", "<ul><li>Oublier le <code>;</code> à la fin d'une ligne, ou une accolade fermante <code>}</code>.</li><li>Mauvais chemin dans le <code>link</code> : c'est <code>css/style.css</code>, pas <code>style.css</code>.</li><li>Un élément « fixé » se détache de la page et <strong>cache le contenu</strong> derrière lui : prévoyez une marge ou un <em>padding</em> pour compenser (voir la maquette).</li><li>Ne pas recharger avec <span class=\"kbd\">Ctrl</span>+<span class=\"kbd\">F5</span> quand le style semble ne pas changer : le navigateur garde parfois l'ancienne version en mémoire.</li></ul>")}</section>

<section class="step rv" id="liste"><span class="stepno">Étape 8</span><h2>Évolution : une liste déroulante <span class="badge">≈ 20 min</span></h2>
<p class="lead">Taper du SQL n'est pas pratique pour {t['who']}. Remplacez la zone de texte par une <strong>liste déroulante</strong> de requêtes toutes prêtes. L'utilisateur voit un <em>libellé clair</em> (par exemple « {labelsEx} »), mais c'est la <em>requête SQL</em> associée qui part au serveur. L'élément doit <strong>garder l'attribut <code>name</code></strong> d'origine. Cliquez dans la liste ci-dessous pour voir le principe :</p>
{qdemo(t['qopts'])}
{pas([("Chercher comment faire", "Vous devez trouver <strong>vous-même</strong> comment construire une liste déroulante et associer une requête à chaque choix (documentation MDN, W3Schools…), <strong>sans utiliser d'IA</strong>.", "Mots-clés à chercher sur MDN : <em>select</em>, <em>option</em>, <em>value</em>. Une <code>option</code> a un <em>texte affiché</em> et une <em>valeur</em> : à vous de voir lequel est envoyé."),
      ("Écrire vos requêtes SQL", "Rédigez-les dans un fichier de brouillon. Voir les modèles ci-dessous.", None),
      ("Tester chaque choix", "Choisissez chaque entrée, exécutez, regardez : tableau, ou message d'erreur dans la bonne zone.", None)])}
<details class="hint"><summary>Rappel : modèles de requêtes SQL</summary><div class="in"><p>Ce sont des <em>modèles</em> : à vous de remplacer les mots en majuscules par les vrais noms de tables et de colonnes (voir étape 3).</p>
<pre>SELECT * FROM TABLE
SELECT colonne1, colonne2 FROM TABLE WHERE colonne = 'valeur'
SELECT COUNT(*) FROM TABLE
SELECT colonne, COUNT(*) FROM TABLE GROUP BY colonne
SELECT ... FROM TABLE1 JOIN TABLE2 ON TABLE2.id = TABLE1.colonne_lien</pre></div></details>
<h3>Ce que doit contenir votre liste</h3>
{todo('liste', ["<strong>Au moins 3 requêtes correctes</strong> qui utilisent, à elles toutes : une clause <code>WHERE</code>, la fonction <code>COUNT</code>, un <code>GROUP BY</code> et une jointure entre deux tables", "<strong>Une requête erronée</strong> portant sur une table qui n'existe pas", "<strong>Une requête <code>DELETE</code></strong>, que le serveur doit refuser", f"Chaque choix a un <strong>libellé clair</strong> (« {labelsEx} »), pas le code SQL", "L'attribut <code>name</code> de la liste est identique à celui de l'ancien champ texte"])}
<p>Les deux requêtes erronées servent à vérifier que les messages d'erreur s'affichent bien dans la zone prévue.</p>
{box("pit", "<ul><li>Afficher le code SQL à l'utilisateur au lieu d'un libellé clair.</li><li>Changer ou oublier l'attribut <code>name</code> de la liste : le programme ne trouvera plus rien à envoyer.</li><li>Une apostrophe mal fermée dans une requête, ou une faute dans un nom de table (sauf pour la requête volontairement fausse !).</li></ul>")}</section>

<section class="step rv" id="plus"><span class="stepno">Étape 9</span><h2>Pour aller plus loin</h2>
<p class="lead">Si vous avez terminé en avance :</p>
{todo('plus', t['plus'])}
</section>
{lexique(LEX_TP)}
</main></div>"""
    return body

def scoped(key, body):
    ids = set(re.findall(r' id="([^"]+)"', body)) - {"progress"}
    for i in ids:
        body = body.replace(f' id="{i}"', f' id="{key}-{i}"').replace(f'href="#{i}"', f'href="#{key}-{i}"')
    return body

panes = "".join(f'<div class="subject" data-subject="{k}" hidden>{scoped(k, tp_page(k, t))}</div>' for k, t in TPS.items())
switch = """<div class="subjbar"><div class="in"><span class="lbl">Sujet du TP :</span>
<button type="button" data-pick="pokemons">Ligue Pokémon</button><button type="button" data-pick="autoecole">Auto-école</button>
<span class="hint">La démarche est la même : seuls la base de données et ses tables changent.</span></div></div>"""
(OUT / "tp.html").write_text(page("TP", switch + panes, "tp.html"))
for old, new in (("tp-pokemons.html", "pokemons"), ("tp-autoecole.html", "autoecole")):
    (OUT / old).write_text(f'<!DOCTYPE html><meta charset="utf-8"><title>Redirection</title><meta http-equiv="refresh" content="0;url=tp.html#{new}"><script>location.replace("tp.html#{new}")</script>')

# ------------------------------------------------------------------ Projet
def term(lines, label="▶ Voir la commande"):
    return f'<div class="card"><div class="term" data-lines="{q("|".join(lines))}"><pre></pre></div><div class="controls"><button class="btn sm typebtn">{label}</button></div></div>'

pj_reqs = [("defer","Script <code>js/gestionFormulaire.js</code> lié dans le <code>&lt;head&gt;</code> avec <code>defer</code>","Aucun formulaire trouvé au chargement : valider la page la recharge sans rien envoyer"),
 ("link","Feuille de style <code>css/style.css</code> liée dans le <code>&lt;head&gt;</code>","Feuille de style non chargée : la page s'affiche sans mise en forme"),
 ("nom","Votre <strong>nom</strong> est affiché dans la page","(aucune erreur dans la console) Votre nom doit apparaître dans la page"),
 ("form","Un <code>&lt;form&gt;</code> de classe <code>formulairePourBDProf</code>","Le choix entre la base de données prof et votre base de données personnelle n'est pas clairement exprimé"),
 ("select","Dans le formulaire : une liste déroulante <code>&lt;select name=\"requete\"&gt;</code> (pas seulement un champ texte)","Uncaught TypeError: Cannot read properties of null (reading 'value')"),
 ("opts","Dans la liste : au moins <strong>4 requêtes SELECT</strong>, dont une sur <strong>plusieurs tables</strong> (JOIN)","(aucune erreur dans la console) Moins de 4 requêtes proposées"),
 ("button","Dans le formulaire : un bouton d'envoi <code>&lt;input type=\"submit\"&gt;</code>","Impossible de valider le formulaire : pas de bouton d'envoi"),
 ("bd","Un conteneur de classe <code>affichageBD</code>","Uncaught TypeError: Cannot read properties of null (reading 'append')"),
 ("table","Dans ce conteneur : une balise <code>&lt;table&gt;</code> <strong>vide</strong> (le script la remplit)","Uncaught TypeError: Cannot read properties of null (reading 'append')"),
 ("err","Un conteneur de classe <code>affichageDesErreurs</code> (vide)","Uncaught TypeError: Cannot read properties of null (reading 'append')")]
pj_lines=[("<head>","defer link"),('  <script src="js/gestionFormulaire.js" defer></script>',"defer"),('  <link rel="stylesheet" href="css/style.css">',"link"),("</head>","defer link"),("<body>",""),
 ("  <h1>Prénom NOM</h1>","nom"),('  <form class="formulairePourBDProf">',"form"),('    <select name="requete">',"form select"),
 ('      <option value="SELECT …">Libellé 1</option>   … au moins 4',"form select opts"),("    </select>","form select"),('    <input type="submit" value="Exécuter">',"form button"),("  </form>","form"),
 ('  <div class="affichageBD">',"bd"),("    <table></table>","bd table"),("  </div>","bd"),
 ('  <div class="affichageDesErreurs"></div>',"err"),("</body>","")]

pj_join = joindemo("pokemons.espece_id","especes.id",
  table_html("pokemons",["id","surnom","niveau","espece_id"],[(1,"Sparky",12,3),(2,"Flamme",20,1),(3,"Bulle",15,2)],[1,2],3,"data-l"),
  table_html("especes",["id","nom","type1"],[(1,"Salamèche","Feu"),(2,"Carapuce","Eau"),(3,"Pikachu","Électrik")],[1,2],0,"data-r"),
  ["surnom","niveau","nom (espèce)","type1"])

pj_schema = schema([("especes",[("id","pk","clé"),("nom","",""),("type1","",""),("type2","",""),("pv_base","",""),("attaque_base","",""),("legendaire","","0/1")]),
  ("dresseurs",[("id","pk","clé"),("nom","",""),("ville","",""),("badges","","")]),
  ("pokemons",[("id","pk","clé"),("surnom","",""),("niveau","",""),("espece_id","fk","→ especes.id"),("dresseur_id","fk","→ dresseurs.id")]),
  ("combats",[("id","pk","clé"),("vainqueur_id","fk","→ pokemons.id"),("perdant_id","fk","→ pokemons.id"),("date_combat","","")])])

def _step(n, title, text, seq, tag, cap, hint=None):
    h = f'<details class="hint"><summary>Un coup de pouce</summary><div class="in">{hint}</div></details>' if hint else ""
    return f'<li><h4>{title}</h4><p>{text}</p><button class="btn sm" data-seq="{seq}" data-tag="{tag}" data-cap="{q(cap)}">▶ Voir où ça se passe</button>{h}</li>'

pj_pas = """<div class="card"><div class="stick"><div class="seqbox net">
<div class="node" data-node="pc"><b>VM R192</b><small>votre poste de travail</small></div>
<div class="node" data-node="gw"><b>Passerelle</b><small>10.192.12.11</small></div>
<div class="node" data-node="ct"><b>Votre serveur etu0xx</b><small>Apache · /var/www/html</small></div>
<div class="node" data-node="db"><b>Base de données</b><small>même machine</small></div>
<div class="packet">·</div></div>
<p class="caption">Cliquez sur « Voir où ça se passe » dans une étape.</p></div>
<ol class="pas">""" + "".join([
 _step(1, "Récupérer vos identifiants", "Depuis la VM R192 (ouverte via l'ENT), demandez vos informations de connexion sur la page des serveurs : vous les recevez par mail (voir « D'abord : récupérer vos identifiants » plus bas).", "pc,gw,pc", "8443", "La VM demande la page des serveurs (port 8443) à la passerelle ; vos identifiants vous reviennent par mail."),
 _step(2, "Vous connecter en SSH", "Sur la VM, ouvrez un [[terminal]] et tapez la commande <code>ssh</code> de votre mail (détails plus bas).", "pc,gw,ct", "SSH", "SSH : votre terminal « entre » dans votre serveur par votre port SSH. Ce que vous tapez ensuite s'exécute là-bas."),
 _step(3, "Installer Apache", "Deux commandes pour installer le logiciel qui sert vos pages.", "ct", "apt", "Les commandes s'exécutent dans votre serveur : Apache s'y installe."),
 _step(4, "Vérifier que le serveur répond", "Ouvrez l'adresse de votre mail dans le navigateur de la VM : vous voyez la page « Apache2 Default Page ».", "pc,gw,ct,gw,pc", "WEB", "HTTP : le navigateur demande la page par votre port web ; Apache la renvoie."),
 _step(5, "Créer et déposer votre site", "Écrivez votre page HTML/CSS et déposez-la dans <code>/var/www/html</code> (avec nano ou FileZilla).", "pc,gw,ct", "SFTP", "SFTP/nano : vos fichiers arrivent dans le dossier /var/www/html de votre serveur."),
 _step(6, "Tester l'ensemble, puis contrôler", "Ouvrez votre site, validez le formulaire : la requête fait le tour (voir l'animation suivante), puis parcourez la checklist de la dernière étape.", "pc,gw,ct,db,ct,gw,pc", "TEST", "Votre page demande des données : elles viennent de la base, via votre serveur, et reviennent à votre navigateur.")]) + """</ol></div>"""
pj_files = """<h3>Les fichiers fournis (zip Moodle)</h3>
<div class="card"><div class="tree"><div class="f">Projet_BaseEtudiants/</div><div class="f">├── index.html <span class="todo">← à créer (votre page)</span></div><div class="f">├── css/</div><div class="f">│   └── style.css <span class="given">← fourni : feuille de style de départ (thème sombre), à adapter</span></div><div class="f">└── js/</div><div class="f">&nbsp;&nbsp;&nbsp;&nbsp;└── gestionFormulaire.js <span class="given">← fourni, à ne pas modifier</span></div></div></div>
<h3>Ce que fait le script fourni, dans l'ordre</h3>
""" + pas([("Au chargement de la page", "Il cherche tous les <code>&lt;form&gt;</code> de la page et se met à « écouter » leur validation. Si le script s'exécute <em>avant</em> que la page soit lue (pas de <code>defer</code>), il ne trouve aucun formulaire et ne surveille rien : <strong>sans aucune erreur visible</strong>, valider le formulaire recharge simplement la page.", None),
  ("Quand vous validez le formulaire", "Il empêche le rechargement de la page, puis regarde la <strong>classe</strong> du formulaire. <code>formulairePourBDProf</code> : il utilisera la base de données enseignant (adresse <code>http://10.192.12.11/pokemons/query.php</code>). Toute autre classe : il affiche « le choix entre la base de données prof et votre base de données personnelle n'est pas clairement exprimé ».", None),
  ("Il lit la requête choisie", "Dans l'élément dont l'attribut <code>name</code> vaut <code>requete</code> (liste déroulante, champ texte ou boutons radio). Il l'envoie au serveur par la méthode POST, dans un champ nommé <code>texteRequete</code>.", None),
  ("Il affiche la réponse", "Il efface l'ancien résultat, puis remplit le <code>&lt;table&gt;</code> qui se trouve dans l'élément de classe <code>affichageBD</code> : <strong>ce <code>&lt;table&gt;</code> doit exister dans votre page</strong>, vide. En cas de problème, il écrit un paragraphe dans l'élément de classe <code>affichageDesErreurs</code>.", None)]) + """
<div class="callout info"><p>Le script sait aussi gérer un second type de formulaire (classe <code>formulairePourBDEtudiant</code>, qui envoie à <code>php/soumettreRequete.php</code>). Le sujet ne le demande pas : n'en utilisez un que si l'enseignant vous le demande.</p></div>
<p>Le script est « bavard ». Quand tout va bien, la console (<span class="kbd">F12</span>) affiche ceci :</p>
<div class="console"><header><b>Console</b></header><div class="out"><span class="g">Exécution du programme javascript</span><span class="g">Le formulaire a été validé</span><span class="g">Vous cherchez à manipuler la base de données enseignant</span><span class="g">J'ai détecté une saisie par bouton liste déroulante ou champ textuel</span><span class="g">J'ai récupéré ce texte de requête : SELECT * FROM dresseurs</span><span class="g">J'envoie la requête à l'adresse http://10.192.12.11/pokemons/query.php</span><span class="g">L'appel Ajax permettant de récupérer les informations a fonctionné !</span></div></div>"""
pj_pits = "<ul><li>Oublier le <code>&lt;table&gt;&lt;/table&gt;</code> vide dans <code>.affichageBD</code> : erreur <em>Cannot read properties of null (reading 'append')</em>.</li><li>Écrire <code>formulairePourBDProf</code> avec une faute ou une mauvaise majuscule.</li><li>Mettre <code>name=\"requete\"</code> sur la mauvaise balise, ou le remplacer par un <code>id</code>.</li><li>Oublier <code>defer</code> : aucune erreur, mais rien ne se passe.</li><li>Utiliser <code>&lt;button&gt;</code> : ça marche, mais la feuille fournie met en forme <code>input[type=submit]</code>.</li></ul>"
pj_flow = flow("projet", "BDD PROF · boa11.univ-lr.fr")

pj_css = csslab([("Pikachu","Électrik","35"),("Salamèche","Feu","39"),("Carapuce","Eau","44"),("Bulbizarre","Plante","45"),("Roucool","Vol","40"),("Rattata","Normal","30"),("Abra","Psy","25"),("Machoc","Combat","70"),("Nidoran","Poison","46"),("Évoli","Normal","55")],
  "Mon site", ["Nom","Type","PV"], "Erreur : table inconnue",
  [("color","Modifier la couleur d'un élément (ex. l'en-tête)","header {\n  background: #4f46e5;\n  color: white;\n}"),
   ("size","Modifier la taille d'un élément (ex. le bouton)","button {\n  font-size: 1.2rem;\n  padding: .6rem 1.2rem;\n}"),
   ("zebra","Bonus : lignes du tableau alternées","tbody tr:nth-child(even) {\n  background: #eef0ff;\n}")])

proj_body = f"""
{hero("TP final et TE · Licence 1", "Site web, base de données et serveur web <em>pour de vrai</em> ",
 "Vous réutilisez ce que vous avez fait pendant les deux derniers TP et vous mettez en place un projet web <strong>complet</strong> : finaliser le site (HTML + CSS + JS), le connecter à une nouvelle base de données, et apprendre à vous connecter à un serveur web et à le paramétrer.",
 ["Ubuntu 22.04 · R.192","SSH · SFTP · Apache","HTML · CSS · JS · SQL"], '<p style="margin-top:1.2rem"><a class="btn" href="#archi">Commencer ↓</a> <a class="btn ghost" href="sujets/projet-2026.pdf"> Sujet officiel (PDF)</a></p>')}
<div class="wrap layout">
<aside class="side"><b>Sommaire</b><a href="#archi">0 · Vue d'ensemble</a><a href="#serveur">1 · Votre serveur</a><a href="#apache">2 · Installer Apache</a><a href="#visu">3 · Visualiser</a><a href="#deposer">3b · Déposer vos fichiers</a><a href="#site">4 · Créer le site</a><a href="#bdd">5 · La base PROF</a><a href="#css">6 · Style</a><a href="#rendu">7 · Mise en ligne</a><a href="#lexique">Lexique</a></aside>
<main>
<section class="step rv" id="archi"><h2>Vue d'ensemble</h2>
<div class="callout ok"><p><strong>Pourquoi ce projet ?</strong> Dans les TP, le serveur était déjà prêt. Ici, <strong>vous mettez en ligne votre propre site</strong> : vous vous connectez à une machine distante, vous installez un serveur web, vous y déposez vos fichiers et vous le reliez à une base de données. C'est le chemin complet, de votre ordinateur jusqu'à une page visible par d'autres. Vous y gagnez une vue d'ensemble de ce qu'est un système d'information, et des gestes (terminal, SSH, transfert de fichiers) que vous réutiliserez dans toute la suite de la licence.</p></div>
<div class="callout ok"><p><strong>Tout premier pas : récupérer votre serveur personnel (<code>etuXXX</code>).</strong></p><ol>
<li>Connectez-vous à l'ENT (<a href="https://ent.univ-lr.fr">ent.univ-lr.fr</a>) avec votre compte, puis : <strong>Mes études → Bureau virtuel Linux</strong> → choisissez la machine virtuelle <strong>« ULR – Ubuntu 22.04 – R.192 »</strong> (login <code>tpuser</code>, mot de passe <code>tpuser</code>).</li>
<li>Dans son navigateur, ouvrez <a href="http://10.192.12.11:8443/">http://10.192.12.11:8443/</a>.</li>
<li>Saisissez votre <strong>adresse mail étudiante</strong>.</li>
<li><strong>Gardez le mail ouvert</strong> : il contient votre conteneur (<code>etu0xx</code>), votre mot de passe, la commande <code>ssh</code> toute prête et l'adresse de votre site.</li></ol>
<p>Détails et tableau d'exemple : <a href="#serveur">section 1 · Votre serveur</a>.</p></div>

<div class="callout err"><strong>Machines virtuelles :</strong> utilisez « <strong>ULR – Ubuntu 22.04 – R.192</strong> » (login <code>tpuser</code>, mot de passe <code>tpuser</code>). <strong>Seuls vos serveurs sont pérennes : les VM R192 sont réinitialisées à chaque déconnexion !</strong> Ne gardez rien d'important dessus.</div>
<p class="lead">Une page web est la partie émergée d'un iceberg : c'est l'<strong>UI</strong> qui permet la communication entre un internaute et un système d'information. Le <strong>[[front|front end]]</strong> réagit aux événements (clic, scroll…) en modifiant la page ou en envoyant des informations au serveur ; le <strong>[[back|back end]]</strong> (PHP ici) interroge la base de données et renvoie les résultats.</p>
<h3>Votre parcours en 6 étapes</h3>
{pj_pas}
<h3>Et quand votre site fonctionne : le chemin d'une requête</h3>
<p>Quand vous validez le formulaire de votre page, voici ce qui se passe, message par message. Les couleurs indiquent qui écrit quoi :</p>
<div class="legend"><span style="--c:var(--orange)"><strong>Orange</strong> : à créer par vous (HTML + CSS)</span><span style="--c:var(--blue)"><strong>Bleu</strong> : fourni, <u>ne pas modifier</u> (JS)</span><span style="--c:var(--green)"><strong>Vert</strong> : fourni, <u>à modifier</u> (PHP)</span></div>
{pj_flow}
<div class="callout info">Sur Moodle, le zip <strong>Projet_BaseEtudiants</strong> contient le programme JavaScript <code>js/gestionFormulaire.js</code> et une feuille de style de départ <code>css/style.css</code>.</div></section>

<section class="step rv" id="serveur"><h2>1 · Mettre en place votre serveur</h2>
<p class="lead">Chaque étudiant a un <strong>serveur virtuel personnel</strong> (un [[conteneur]] <code>etuXXX</code>). Pour que votre site fonctionne : il doit être <strong>déposé sur un serveur web</strong>, se connecter à une base accessible <em>uniquement</em> depuis le réseau <code>10.192.0.0</code>, et être visualisé depuis une machine R192.</p>

<h3>D'abord : récupérer vos identifiants</h3>
<p>Vous n'avez rien à installer ni à créer : <strong>votre serveur existe déjà</strong>. Il suffit de demander ses informations de connexion.</p>
{pas([("Ouvrir une machine virtuelle R192", "Allez sur l'ENT : <a href=\"https://ent.univ-lr.fr\">ent.univ-lr.fr</a>, connectez-vous avec votre compte, ouvrez <strong>Mes études</strong>, choisissez <strong>Bureau virtuel Linux</strong>, puis la machine virtuelle <strong>« ULR – Ubuntu 22.04 – R.192 »</strong> (login <code>tpuser</code>, mot de passe <code>tpuser</code>). Seule cette machine peut accéder à l'adresse de l'étape suivante.", None),
      ("Ouvrir la page des serveurs", "Dans le navigateur de la VM, ouvrez <a href=\"http://10.192.12.11:8443/\">http://10.192.12.11:8443/</a>.", None),
      ("Donner votre adresse mail étudiante", "Saisissez votre adresse mail étudiante : vous recevez <strong>par mail</strong> vos informations de connexion.", "Pas de mail au bout de quelques minutes ? Vérifiez vos courriers indésirables, puis demandez à l'enseignant."),
      ("Garder le mail ouvert", "Il contient tout ce qu'il faut : conteneur, mot de passe, commande <code>ssh</code> à copier, port FileZilla, adresse du site. Gardez-le <strong>privé</strong>. Vous pouvez aussi recopier vos ports dans les cases ci-dessous pour personnaliser les commandes de cette page (elles ne quittent pas votre navigateur).", None)])}
<div class="card"><div class="lbl">Ce que contient le mail de l'enseignant</div>
<table class="t"><thead><tr><th>Dans le mail</th><th>Exemple (serveur n° 000)</th><th>Sert à</th></tr></thead><tbody>
<tr><td><code>Conteneur</code></td><td><code>etu000</code></td><td>savoir de quel serveur il s'agit</td></tr>
<tr><td><code>Hôte</code></td><td><code>10.192.12.11</code></td><td>l'adresse du serveur (la même pour tous)</td></tr>
<tr><td><code>Login</code></td><td><code>etudiant</code></td><td>se connecter (le même pour tous)</td></tr>
<tr><td><code>Mot de passe SSH/SFTP</code></td><td><em>personnel</em></td><td>se connecter en SSH et avec FileZilla</td></tr>
<tr><td><code>Connexion SSH</code></td><td><code>ssh -p 22000 etudiant@10.192.12.11</code></td><td>la commande <strong>toute prête</strong> : copiez-la dans le terminal</td></tr>
<tr><td><code>Port</code> (FileZilla)</td><td><code>22000</code></td><td>le même port que pour SSH</td></tr>
<tr><td><code>Dossier distant</code></td><td><code>/var/www/html</code></td><td>où déposer votre site</td></tr>
<tr><td><code>Empreinte SSH ED25519</code></td><td><code>SHA256:…</code></td><td>vérifier le serveur à la première connexion</td></tr>
<tr><td><code>Votre site HTTP</code></td><td><code>http://10.192.12.11:8000/</code></td><td>l'adresse de votre site (voir ci-dessous)</td></tr></tbody></table></div>
<div class="callout"><p><strong>Deux choses à savoir.</strong> L'adresse de votre site <strong>ne répond pas encore</strong> : elle fonctionnera seulement après l'installation d'Apache (étape 2). Et le mot de passe du mail est celui attribué par l'enseignant : si vous l'avez changé vous-même, c'est le vôtre qui compte.</p></div>
<div class="callout info"><p><strong>Chaque étudiant reçoit des informations différentes.</strong> Les valeurs de ce tableau sont <strong>fictives</strong> (serveur n° 000) : les vôtres sont dans <strong>votre</strong> mail. Si une information manque, demandez-la à l'enseignant avant de continuer.</p></div>
<div class="card vars"><label>Votre port SSH/SFTP (ligne « Connexion SSH » de votre mail)<input data-var="ssh" placeholder="le port de votre mail"></label><label>Votre port web (ligne « Votre site HTTP » de votre mail)<input data-var="http" placeholder="le port de votre mail"></label></div>
<div class="callout info"><p><strong>Que veulent dire les « xx » ?</strong> Là où ce guide écrit <code>etu0xx</code>, il s'agit de <em>votre</em> numéro de conteneur (ligne « Conteneur » de votre mail). Pour les ports, ce guide écrit <code>VOTRE_PORT_SSH</code> et <code>VOTRE_PORT_WEB</code> : ce sont <strong>deux numéros différents</strong>, tous deux dans votre mail. Exemple fictif : conteneur <code>etu000</code>, port SSH <code>22000</code>, port web <code>8000</code>.</p></div>
<h3>Se connecter en [[SSH]]</h3>
<div class="callout"><p><strong>Où taper cette commande ?</strong> Dans un <strong>[[terminal]] ouvert sur la machine virtuelle R192</strong> (pas sur votre ordinateur personnel : les serveurs ne sont accessibles que depuis le réseau <code>10.192</code>). Pour ouvrir le terminal d'Ubuntu : <span class="kbd">Ctrl</span>+<span class="kbd">Alt</span>+<span class="kbd">T</span>, ou cherchez « Terminal » dans le menu <em>Activités</em>. FileZilla se lance de la même façon, sur la VM.</p></div>
<h3>La commande exacte</h3>
<div class="card"><div class="lbl" style="margin-bottom:.5rem;color:var(--err)">Exemple fictif (serveur n° 000) : ce n'est PAS votre port</div><div class="code" style="font-size:1.1rem"><button class="btn sm copy">Copier</button><code style="background:none;border:0;color:inherit;font-size:inherit">ssh -p <span style="color:#d9381e;font-weight:700">22000</span> etudiant@10.192.12.11</code></div>
<p style="margin-bottom:0">Remplacez <strong>22000</strong> par <strong>votre</strong> port SSH. Le plus simple : copiez la ligne « Connexion SSH » de votre mail.</p></div>
<div class="anat-wrap"><div class="anat"><span class="a1" data-l="le programme">ssh</span> <span class="a2" data-l="le port (de votre mail)"> -p 22000</span> <span class="a3" data-l="le login">etudiant</span>@<span class="a4" data-l="l'adresse du serveur">10.192.12.11</span></div></div>
{pas([("Ouvrir le terminal", "Sur la VM R192 : <span class=\"kbd\">Ctrl</span>+<span class=\"kbd\">Alt</span>+<span class=\"kbd\">T</span>. Une fenêtre noire apparaît, avec un curseur qui attend.", None),
      ("Taper (ou coller) la commande", "Écrivez-la <strong>sur une seule ligne</strong>, avec des espaces comme dans l'exemple, puis appuyez sur <span class=\"kbd\">Entrée</span>. Pour coller dans le terminal : <span class=\"kbd\">Ctrl</span>+<span class=\"kbd\">Maj</span>+<span class=\"kbd\">V</span> (et non <span class=\"kbd\">Ctrl</span>+<span class=\"kbd\">V</span>).", None),
      ("Première fois : confirmer le serveur", "Le terminal pose une question avec une [[empreinte]] : voir l'encadré sous la démonstration. Tapez <code>yes</code> si l'empreinte est celle du mail.", None),
      ("Saisir le mot de passe", "Tapez le mot de passe du mail, puis <span class=\"kbd\">Entrée</span>. <strong>Aucun caractère ne s'affiche pendant la saisie, ni points ni étoiles : c'est normal.</strong>", "Vous avez fait une faute ? Le message « Permission denied » apparaît : refaites la commande et retapez le mot de passe lentement."),
      ("Vérifier que vous êtes connecté(e)", "La dernière ligne doit ressembler à <code>etudiant@etu000:~$</code> (avec <em>votre</em> numéro). Vous êtes maintenant <em>dans</em> votre serveur : toutes les commandes que vous tapez s'exécutent là-bas.", None)])}
{term(["$ ssh -p {ssh} etudiant@10.192.12.11","The authenticity of host '[10.192.12.11]:{ssh}' can't be established.","ED25519 key fingerprint is SHA256:xxxxxxxxxxxx","Are you sure you want to continue connecting (yes/no/[fingerprint])? yes","etudiant@10.192.12.11's password: ","Welcome to Ubuntu 22.04 LTS","etudiant@etu0xx:~$ "])}
<div class="callout info"><p><strong>Première connexion : l'[[empreinte]].</strong> La toute première fois, <code>ssh</code> vous demande de confirmer le serveur et affiche son <em>empreinte</em> (<code>SHA256:…</code>). Comparez-la avec la ligne « Empreinte SSH ED25519 » de votre mail : si elles sont identiques, répondez <code>yes</code>. Si elles sont différentes, ne continuez pas et prévenez l'enseignant. FileZilla pose la même question dans une fenêtre.</p></div>
<p>Astuce : le mail contient déjà la commande complète (ligne « Connexion SSH »). Vous pouvez la <strong>copier-coller</strong> telle quelle dans le terminal.</p>
<div class="callout"><strong>À retenir :</strong> utilisez uniquement votre port SSH/SFTP et votre port web · ne partagez pas votre mot de passe · votre site est dans <code>/var/www/html</code> · la base est accessible via <code>10.192.12.11</code>.</div></section>

<section class="step rv" id="apache"><h2>2 · Installer votre serveur web (Apache)</h2>
<p class="lead">Pour que votre serveur devienne un serveur web, installez un service web : <a href="https://httpd.apache.org/">[[Apache]]</a>. Une fois connecté en SSH :</p>
{term(["$ sudo apt update","Reading package lists... Done","$ sudo apt install apache2","Setting up apache2 ...","$ sudo systemctl status apache2","● apache2.service - The Apache HTTP Server","     Active: active (running)"])}
<h3>Gérer le service</h3>
<table class="t"><thead><tr><th>Action</th><th>Commande</th></tr></thead><tbody>
<tr><td>Démarrer</td><td><code>sudo systemctl start apache2</code></td></tr><tr><td>Arrêter</td><td><code>sudo systemctl stop apache2</code></td></tr><tr><td>Redémarrer</td><td><code>sudo systemctl restart apache2</code></td></tr><tr><td>Vérifier son état</td><td><code>sudo systemctl status apache2</code></td></tr></tbody></table>
<h3>Que veulent dire ces commandes ?</h3>
<table class="t"><thead><tr><th>Commande</th><th>Ce qu'elle fait</th></tr></thead><tbody>
<tr><td><code>ssh</code></td><td>Se connecter à un autre ordinateur à distance</td></tr>
<tr><td><code>sudo</code></td><td>« Exécuter en administrateur » (le mot de passe est demandé, rien ne s'affiche)</td></tr>
<tr><td><code>apt update</code> / <code>apt install</code></td><td>Mettre à jour la liste des logiciels / installer un logiciel</td></tr>
<tr><td><code>systemctl status apache2</code></td><td>Demander si le service Apache fonctionne (cherchez <code>active (running)</code>)</td></tr>
<tr><td><code>cd dossier</code></td><td>Aller dans un dossier</td></tr>
<tr><td><code>ls</code> / <code>pwd</code></td><td>Lister les fichiers du dossier / afficher le dossier où l'on est</td></tr>
<tr><td><code>nano fichier</code></td><td>Ouvrir un éditeur de texte simple dans le terminal</td></tr>
<tr><td><code>chown -R etudiant:etudiant /var/www/html</code></td><td>Vous donner le droit de modifier les fichiers du site</td></tr></tbody></table></section>

<section class="step rv" id="visu"><h2>3 · Visualiser votre site</h2>
<p class="lead">Depuis le navigateur de votre machine virtuelle Ubuntu R192 :</p>
<div class="card"><div class="lbl" style="margin-bottom:.5rem;color:var(--err)">Exemple fictif : ce n'est PAS votre adresse</div><div class="code" style="font-size:1.1rem">http://10.192.12.11:8000/</div>
<p style="margin-bottom:0">Le seul morceau qui change d'un étudiant à l'autre est le <strong>numéro après les deux-points : votre port web</strong>. Vous le trouvez dans la ligne <strong>« Votre site HTTP »</strong> de votre mail : copiez cette adresse telle quelle dans le navigateur de la VM.</p></div>
<div class="anat-wrap"><div class="anat"><span class="a1" data-l="le protocole">http://</span><span class="a2" data-l="l'adresse du serveur (la même pour tous)">10.192.12.11</span><span class="a3" data-l="votre port web (dans votre mail)">:8000</span>/</div></div>
<p>Avec les valeurs que vous avez saisies plus haut : <code>http://10.192.12.11:<strong data-var-out="http"></strong>/</code></p>
<p>Si l'installation s'est bien passée, vous voyez la page « <strong>Apache2 Default Page – It works!</strong> » : c'est le site par défaut d'Apache, que vous allez remplacer.</p></section>

<section class="step rv" id="deposer"><h2>3b · Modifier et déposer le site</h2>
<div class="grid2"><div><h3>Option A · en ligne de commande</h3>
<p>Les fichiers sont dans <code>/var/www/html/</code>. Autorisez d'abord votre compte à les modifier, puis remplacez la page d'accueil. Dans nano : <span class="kbd">Ctrl</span>+<span class="kbd">O</span> enregistre, <span class="kbd">Ctrl</span>+<span class="kbd">X</span> quitte.</p>
{term(["$ sudo chown -R etudiant:etudiant /var/www/html","$ cd /var/www/html","$ nano index.html"])}</div>
<div><h3>Option B · avec FileZilla ([[SFTP]])</h3>
<p>Mettre un site « en ligne » = déposer ses fichiers sur le serveur.</p>
<table class="t"><thead><tr><th>Paramètre</th><th>Valeur</th></tr></thead><tbody><tr><td>Protocole</td><td>SFTP</td></tr><tr><td>Hôte</td><td><code>sftp://10.192.12.11</code></td></tr><tr><td>Port</td><td><strong data-var-out="ssh"></strong> (votre port SSH)</td></tr><tr><td>Identifiant</td><td><code>etudiant</code></td></tr><tr><td>Mot de passe</td><td>celui reçu par mail</td></tr><tr><td>Répertoire distant</td><td><code>/var/www/html/</code></td></tr></tbody></table>{box('err', '<p><strong>Erreur « Impossible d’établir une connexion FTP à un serveur SFTP » ?</strong> Dans la barre « Connexion rapide », FileZilla utilise le FTP par défaut. Écrivez <code>sftp://</code> <strong>devant</strong> l’hôte : <code>sftp://10.192.12.11</code> (et non <code>10.192.12.11</code> seul). Gardez le même port, le même identifiant et le même mot de passe.</p>')}</div></div></section>

<section class="step rv" id="site"><h2>4 · Créer votre site (HTML + CSS)</h2>
<p class="lead">Reprenez et adaptez la page du TP précédent (mêmes idées : formulaire, zone de résultats, zone d'erreurs). Elle doit permettre à l'internaute de choisir une requête SQL à consulter. <strong>Le formulaire ne doit pas se limiter à un champ texte</strong> (docs : <a href="https://developer.mozilla.org/fr/docs/Web/HTML/Reference/Elements/form">form</a>, <a href="https://developer.mozilla.org/fr/docs/Web/HTML/Reference/Elements/input">input</a>, <a href="https://www.w3schools.com/html/html_forms.asp">W3Schools</a>). Votre page doit aussi être <strong>valide</strong> (<a href="https://validator.w3.org/">validator.w3.org</a>) et afficher <strong>votre nom</strong>. Cochez le cahier des charges :</p>
{pj_files}
<h3>Le cahier des charges de votre page</h3>
<p>Cochez chaque exigence : la ligne correspondante se construit, et la console vous montre l'erreur que le script <em>fourni</em> afficherait si elle manquait.</p>
{builder("gestionFormulaire.js", pj_reqs, pj_lines, "le script ne fonctionnera pas correctement")}
{box("pit", pj_pits)}
<h3>Pourquoi <code>defer</code> ?</h3>
<p>Ici le script cherche les formulaires <strong>dès son chargement</strong>. Observez ce qui se passe sans <code>defer</code> :</p>
{deferdemo("silent")}</section>

<section class="step rv" id="bdd"><h2>5 · La base de données PROF</h2>
<p class="lead">La base fournie (hébergée sur <code>boa11.univ-lr.fr</code>) contient plusieurs tables reliées entre elles.</p>
{pj_schema}
<h3>Comment la jointure relie deux tables</h3>
<p>Une de vos requêtes doit porter sur <strong>plusieurs tables</strong>. Observez comment <code>pokemons.espece_id</code> retrouve sa ligne dans <code>especes</code> :</p>
{pj_join}</section>

<section class="step rv" id="css"><h2>6 · Mise en forme</h2>
<p class="lead">Une feuille de style de départ est fournie (<code>css/style.css</code>, thème sombre) : liez-la à votre page, puis adaptez-la. Elle doit <strong>obligatoirement modifier la taille et la couleur d'au moins 2 éléments</strong> de votre site. Pour le reste, vous êtes libres : choix artistiques !</p>
{pj_css}</section>

<section class="step rv" id="rendu"><h2>7 · Mise en ligne et checklist finale</h2>
<p class="lead">N'oubliez pas de déposer votre site sur votre serveur web. Dernière vérification avant de rendre :</p>
{todo('rendu', ["Apache installé et démarré sur mon serveur", "Mes fichiers sont dans <code>/var/www/html</code>", "Le formulaire propose au moins 4 requêtes dont une sur plusieurs tables", "Une balise <code>&lt;table&gt;</code> vide est dans <code>.affichageBD</code> : le tableau de résultats s'y affiche", "Les erreurs s'affichent dans <code>.affichageDesErreurs</code>", "Mon nom est affiché dans la page", "La page est valide sur validator.w3.org", "Le CSS modifie taille et couleur d'au moins 2 éléments", "Mon site s'ouvre depuis une VM R192 sur mon port web"])}
{box("pit", "<ul><li><strong>Connection refused / timed out</strong> : mauvais port, ou vous n'êtes pas sur une VM R192.</li><li><strong>Le site ne s'ouvre pas</strong> : vérifiez <code>http</code> (et non https), votre port web, et <code>systemctl status apache2</code>.</li><li><strong>Je vois toujours la page « Apache2 Default Page »</strong> : votre <code>index.html</code> n'est pas dans <code>/var/www/html</code>, ou rechargez avec <span class=\"kbd\">Ctrl</span>+<span class=\"kbd\">F5</span>.</li><li><strong>Permission denied en enregistrant un fichier</strong> : vous avez oublié la commande <code>chown</code>.</li><li><strong>Tout a disparu sur la VM R192</strong> : normal, elle est réinitialisée à chaque déconnexion. Travaillez sur votre serveur.</li></ul>")}
{stuck()}
<h2 style="text-align:center;margin-top:2.5rem">Bon courage ! </h2></section>
{lexique(LEX_PJ)}
</main></div>"""
(OUT / "projet.html").write_text(page("Projet", proj_body, "projet.html"))

# ------------------------------------------------------------------ Bases
bases = f"""
{hero("Avant de commencer", "Les bases", "Ce qu'il faut connaître avant les TP et le projet : la machine virtuelle, Linux et le terminal, le réseau, le navigateur, une page web, une base de données.", ["≈ 20 minutes", "Aucun prérequis"])}
<div class="wrap layout">
<aside class="side"><b>Sommaire</b><a href="#vm">1 · La machine virtuelle</a><a href="#linux">2 · Les dossiers de Linux</a><a href="#terminal">3 · Le terminal</a><a href="#reseau">4 · Le réseau</a><a href="#nav">5 · Le navigateur</a><a href="#web">6 · Une page web</a><a href="#bdd">7 · Une base de données</a></aside>
<main>
<section class="step rv" id="vm"><span class="stepno">1</span><h2>La machine virtuelle</h2>
<p class="lead">Une [[machine virtuelle|machine virtuelle (VM)]] est <strong>un ordinateur simulé</strong>, qui s'ouvre dans une fenêtre de votre navigateur. Vous y travaillez sans toucher à votre vrai ordinateur.</p>
{pas([("Allez sur l'ENT", "<a href=\"https://ent.univ-lr.fr\">ent.univ-lr.fr</a> : connectez-vous avec votre compte d'étudiant.", None),
      ("Ouvrez la VM", "<strong>Mes études → Bureau virtuel Linux</strong>, puis la machine voulue (tableau ci-dessous).", None),
      ("Connectez-vous à la VM", "Si on vous demande un login : <code>tpuser</code>, mot de passe <code>tpuser</code>. Un bureau Linux apparaît : vous êtes dans la VM.", None)])}
<table class="t"><thead><tr><th>Pour…</th><th>Machine virtuelle</th></tr></thead><tbody>
<tr><td>Linux, réseau, projet (serveurs <code>etuXXX</code>)</td><td><strong>« ULR – Ubuntu 22.04 – R.192 »</strong> (version « - 1 »)</td></tr>
<tr><td>Création de sites web (VS Code)</td><td>la machine <strong>« Dev web »</strong></td></tr></tbody></table>
{box("pit", "<ul><li>Avant de fermer la VM, <strong>demandez à votre enseignant si vos fichiers y sont conservés</strong> d'une séance à l'autre.</li></ul>")}
</section>
<section class="step rv" id="linux"><span class="stepno">2</span><h2>Les dossiers de Linux</h2>
<p class="lead">Tout part de la racine <code>/</code>. Les dossiers que vous croiserez :</p>
<table class="t"><thead><tr><th>Dossier</th><th>Ce qu'il contient</th></tr></thead><tbody>
<tr><td><code>/home</code></td><td>Les dossiers personnels des utilisateurs (le vôtre : <code>/home/tpuser</code>, noté <code>~</code>).</td></tr>
<tr><td><code>/etc</code></td><td>Les fichiers de configuration du système.</td></tr>
<tr><td><code>/var/www/html</code></td><td>Les fichiers du site que sert Apache (projet).</td></tr>
<tr><td><code>/tmp</code></td><td>Des fichiers temporaires.</td></tr>
<tr><td><code>/bin</code>, <code>/sbin</code></td><td>Les programmes essentiels du système.</td></tr></tbody></table>
</section>
<section class="step rv" id="terminal"><span class="stepno">3</span><h2>Le terminal</h2>
<p class="lead">Un [[terminal]] est une fenêtre où l'on <strong>donne des ordres à l'ordinateur en les écrivant</strong>, au lieu de cliquer. Le programme qui les comprend s'appelle le [[shell]] (sous Linux : <strong>bash</strong>). On s'en sert pour travailler sur un serveur, qui n'a pas d'écran.</p>
<p>Sur la VM, ouvrez-le avec <span class="kbd">Ctrl</span>+<span class="kbd">Alt</span>+<span class="kbd">T</span>.</p>
<h3>Lire l'invite</h3>
<div class="card"><pre>tpuser@u22…:~$ <b>ls</b></pre><p><code>tpuser</code> = votre login · <code>u22…</code> = le nom de la machine (il contient un numéro propre à la vôtre) · <code>~</code> = vous êtes dans votre dossier personnel · <code>$</code> = vous pouvez écrire. Tapez votre commande <strong>après le <code>$</code></strong>, puis <span class="kbd">Entrée</span>.</p></div>
<h3>Les commandes essentielles</h3>
<table class="t"><thead><tr><th>Commande</th><th>À quoi elle sert</th><th>Exemple</th></tr></thead><tbody>
<tr><td><code>pwd</code></td><td>Affiche le dossier où vous êtes</td><td><code>pwd</code></td></tr>
<tr><td><code>ls</code></td><td>Liste le contenu du dossier</td><td><code>ls -la</code> (détails + fichiers cachés)</td></tr>
<tr><td><code>cd</code></td><td>Change de dossier</td><td><code>cd css</code> · <code>cd ..</code> (remonter) · <code>cd ~</code></td></tr>
<tr><td><code>mkdir</code></td><td>Crée un dossier</td><td><code>mkdir projet</code></td></tr>
<tr><td><code>touch</code></td><td>Crée un fichier vide</td><td><code>touch notes.txt</code></td></tr>
<tr><td><code>cp</code> · <code>mv</code></td><td>Copie · déplace ou renomme</td><td><code>cp a.txt b.txt</code> · <code>mv a.txt dossier/</code></td></tr>
<tr><td><code>rm</code></td><td>Supprime un fichier (<strong>sans corbeille</strong>)</td><td><code>rm fichier.txt</code></td></tr>
<tr><td><code>cat</code></td><td>Affiche le contenu d'un fichier</td><td><code>cat fichier.txt</code></td></tr>
<tr><td><code>nano</code></td><td>Édite un fichier dans le terminal</td><td><code>nano index.html</code></td></tr>
<tr><td>[[sudo]]</td><td>Exécute avec les droits d'administrateur</td><td><code>sudo apt update</code></td></tr>
<tr><td><code>chown</code> · <code>chmod</code></td><td>Change le propriétaire · les permissions d'un fichier</td><td><code>sudo chown -R etudiant:etudiant /var/www/html</code></td></tr>
<tr><td><code>man</code></td><td>Affiche le manuel d'une commande</td><td><code>man ls</code></td></tr>
<tr><td><code>ssh</code></td><td>Se connecte à un autre ordinateur</td><td>voir la page Projet</td></tr></tbody></table>
{box("tip", "<ul><li>Touche <span class=\"kbd\">↑</span> : rappelle la commande précédente. Touche <span class=\"kbd\">Tab</span> : complète un nom de fichier.</li><li>Quand vous tapez un mot de passe, <strong>rien ne s'affiche</strong> : c'est normal.</li><li>Les majuscules comptent : <code>Documents</code> et <code>documents</code> sont deux noms différents.</li></ul>")}
</section>
<section class="step rv" id="reseau"><span class="stepno">4</span><h2>Le réseau</h2>
<p class="lead">Un message est découpé en petits paquets. Chaque paquet porte l'adresse de départ et d'arrivée.</p>
<div class="grid2">
<div class="card"><h3>[[serveur|Serveur]]</h3><p>Un ordinateur toujours allumé qui répond aux demandes des autres.</p></div>
<div class="card"><h3>[[IP|Adresse IP]]</h3><p>L'adresse d'une machine sur le réseau, comme <code>10.192.12.11</code> : le numéro de la rue.</p></div>
<div class="card"><h3>[[adresse MAC|Adresse MAC]]</h3><p>L'identité unique de la carte réseau : elle sert à se parler sur le <em>même</em> réseau local.</p></div>
<div class="card"><h3>[[port|Port]]</h3><p>Une porte précise de la machine, comme <code>8443</code> : le numéro de l'appartement.</p></div></div>
<h3>Deux commandes pour observer</h3>
<table class="t"><thead><tr><th>Commande</th><th>Ce qu'elle montre</th></tr></thead><tbody>
<tr><td><code>ip a</code></td><td>Vos interfaces réseau, avec leur adresse IP et leur adresse MAC.</td></tr>
<tr><td><code>ping -c 4 google.com</code></td><td>Teste si une machine répond (4 essais) et mesure le temps de trajet.</td></tr></tbody></table>
<p>[[HTTP]] est la langue que parlent le navigateur et le serveur pour s'échanger des pages.</p>
</section>
<section class="step rv" id="nav"><span class="stepno">5</span><h2>Le navigateur</h2>
<p class="lead">Le navigateur (Firefox, Chrome…) <strong>demande des pages à des serveurs et les affiche</strong>.</p>
<p>La touche <span class="kbd">F12</span> ouvre les <strong>outils de développement</strong> : vous voyez en même temps la page, le texte HTML qui la décrit, et sa feuille de style.</p>
<ul><li><strong>Inspecteur</strong> : montre le code HTML de chaque élément de la page.</li><li><strong>[[console]]</strong> : le navigateur y écrit ses erreurs en rouge. <em>C'est votre meilleur outil pour trouver un problème.</em></li><li><span class="kbd">F5</span> : recharger la page, après chaque modification.</li></ul>
</section>
<section class="step rv" id="web"><span class="stepno">6</span><h2>Une page web</h2>
<p class="lead">Un site est un <strong>dossier de fichiers</strong> : chacun a un rôle.</p>
<table class="t"><thead><tr><th>Fichier</th><th>Rôle</th></tr></thead><tbody>
<tr><td><code>.html</code> ([[HTML]])</td><td>La structure et le contenu, avec des [[balise|balises]] : <code>&lt;p&gt;texte&lt;/p&gt;</code>.</td></tr>
<tr><td><code>.css</code> ([[CSS]])</td><td>L'apparence : couleurs, tailles, disposition.</td></tr>
<tr><td><code>.js</code> ([[JavaScript]])</td><td>Le comportement : réagir à un clic, modifier la page.</td></tr></tbody></table>
<ul><li>Une balise peut contenir d'autres balises : la page est un <strong>arbre</strong>, que le navigateur appelle le [[DOM]].</li><li>Un [[attribut]] précise une balise : dans <code>&lt;a href="equipe.html"&gt;</code>, <code>href</code> dit où mène le lien.</li><li>Le <strong>chemin</strong> compte : <code>css/style.css</code> = le fichier <code>style.css</code> dans le dossier <code>css</code>.</li></ul>
<h3>Écrire le code</h3>
<p>On utilise un éditeur pour le code (<strong>Visual Studio Code</strong>), pas Word. <strong>Ouvrez le dossier</strong> du site (Fichier → Ouvrir un dossier), pas un seul fichier : c'est le mode « projet ». Enregistrez avec <span class="kbd">Ctrl</span>+<span class="kbd">S</span>, puis ouvrez <code>index.html</code> dans le navigateur.</p>
</section>
<section class="step rv" id="bdd"><span class="stepno">7</span><h2>Une base de données</h2>
<p class="lead">Une [[base de données]] range l'information dans des [[table|tables]], comme des tableaux : une colonne par type d'information, une ligne par enregistrement.</p>
<div class="grid2">
<div class="card"><h3>[[clé primaire|Clé primaire]]</h3><p>La colonne qui identifie chaque ligne de façon unique (par exemple un numéro d'étudiant).</p></div>
<div class="card"><h3>[[clé étrangère|Clé étrangère]]</h3><p>Une colonne qui contient la clé primaire d'<em>une autre</em> table : elle relie les deux tables.</p></div></div>
<p>Le logiciel qui les gère est un [[SGBD]] (MySQL, par exemple, avec l'interface phpMyAdmin). On lui parle en SQL : <code>SELECT nom, prenom FROM Etudiant</code>.</p>
<p style="margin-top:1.2rem"><a class="btn" href="tp.html">Passer au TP</a> <a class="btn ghost" href="projet.html">Voir le projet</a></p>
</section>
</main></div>"""
(OUT / "bases.html").write_text(page("Les bases", bases, "bases.html"))

# ------------------------------------------------------------------ Index
idx = f"""
{hero("Introduction aux Systèmes Informatiques · L1 Informatique", "Les TP et le projet, <em>pas à pas</em>", "Choisissez ce que vous voulez faire.", [])}
<div class="wrap">
<section style="padding:1rem 0 3rem"><div class="cards">
<a class="tile" href="bases.html"><div class="em">AVANT</div><h3>Les bases</h3><p>ENT, machine virtuelle, terminal, navigateur.</p></a>
<a class="tile" href="tp.html"><div class="em">TP</div><h3>Les TP</h3><p>Ligue Pokémon ou Auto-école : créer une page web connectée à une base de données.</p></a>
<a class="tile" href="projet.html"><div class="em">PROJET</div><h3>Le projet</h3><p>Votre serveur, votre site, votre base de données.</p></a></div></section>
</div>"""
(OUT / "index.html").write_text(page("Accueil", idx, "index.html"))
print("ok")
