/* Read-only, source-bound atlas. No third-party scripts or runtime API. */
(() => {
  "use strict";
  const DEFAULT = "ORG-IT-LOGGIA-P2-1970-1981";
  const PAGE_SIZE = 24;
  let activeRoot;
  let activeView;
  const own = (object, key) => Object.hasOwn(object, key) ? object[key] : undefined;
  const sorted = (values, name) => [...values].sort((a, b) =>
    name(a).localeCompare(name(b), "de") || a.id.localeCompare(b.id));
  const el = (tag, text, cls) => {
    const node = document.createElement(tag);
    if (text !== undefined) node.textContent = text;
    if (cls) node.className = cls;
    return node;
  };
  function link(text, href, cls) {
    const node = el("a", text, cls);
    node.href = href;
    // Let the browser resolve deep source anchors after the full catalogue loads.
    // Instant navigation can restore the atlas scroll offset instead.
    if (href.includes("quellen/#src-")) node.target = "_self";
    return node;
  }
  function hash(state) {
    const query = new URLSearchParams();
    for (const [key, value] of Object.entries(state)) {
      if (value) query.set(key, value);
    }
    return "#" + query.toString();
  }
  function yearOf(date) {
    const match = /^(\d{4})(?:-|$)/.exec(String(date || ""));
    return match ? Number(match[1]) : null;
  }
  function matchesYear(edge, year) {
    if (!year) return true;
    const start = yearOf(edge.period.start);
    const end = yearOf(edge.period.end) ?? start;
    // A documented start without end is not evidence of continuing activity.
    return start !== null && start <= Number(year) && end >= Number(year);
  }
  function periodLabel(period) {
    return [period?.start, period?.end].filter(Boolean).join(" – ") || "Zeitraum nicht registriert";
  }
  function init(root, data) {
    const nodes = data.nodes, edges = data.relations, sources = data.sources;
    const nodeList = sorted(Object.values(nodes), n => n.name);
    const allEdges = Object.values(edges);
    const adjacent = new Map(nodeList.map(n => [n.id, []]));
    for (const edge of allEdges) {
      adjacent.get(edge.from).push(edge);
      if (edge.to !== edge.from) adjacent.get(edge.to).push(edge);
    }
    const label = id => own(nodes, id)?.name || id;
    const evidence = id => own(data.evidence_labels, id) || id;
    const controls = el("form", undefined, "mv-atlas-controls");
    const query = el("input");
    query.type = "search";
    query.id = "mv-atlas-query";
    query.placeholder = "Name, ID, Land oder Typ";
    const choices = el("select");
    choices.id = "mv-atlas-focus";
    choices.size = 5;
    const choose = el("button", "Fokus öffnen", "md-button md-button--primary");
    choose.type = "submit";
    const level = el("select");
    level.id = "mv-atlas-level";
    const kind = el("select");
    kind.id = "mv-atlas-kind";
    const year = el("input");
    year.id = "mv-atlas-year";
    year.type = "number";
    year.min = "1000";
    year.max = "9999";
    year.step = "1";
    year.placeholder = "z. B. 1980";
    function option(value, text) {
      const o = el("option", text);
      o.value = value;
      return o;
    }
    level.append(option("", "Alle Evidenzstufen"));
    for (const [key, value] of Object.entries(data.evidence_labels)) {
      level.append(option(key, value));
    }
    kind.append(option("", "Alle Beziehungstypen"));
    for (const type of [...new Set(allEdges.map(e => e.type))].sort()) {
      kind.append(option(type, type.replaceAll("_", " ")));
    }
    function field(name, input) {
      const wrapper = el("div", undefined, "mv-atlas-field");
      const l = el("label", name);
      l.htmlFor = input.id;
      wrapper.append(l, input);
      return wrapper;
    }
    const finder = el("div", undefined, "mv-atlas-finder");
    finder.append(field("Akteur oder Fall suchen", query), field("Treffer", choices), choose);
    const filters = el("div", undefined, "mv-atlas-filters");
    filters.append(field("Evidenz", level), field("Beziehungstyp", kind), field("Belegtes Jahr", year));
    controls.append(finder, filters);
    const filterHelp = el("p", "Jahresfilter: Nur ausdrücklich datierte Beziehungen. Ohne Endjahr zählt allein das belegte Anfangsjahr.", "mv-atlas-hint");
    const summary = el("p", undefined, "mv-atlas-summary");
    summary.setAttribute("role", "status");
    const content = el("div", undefined, "mv-atlas-content");
    root.replaceChildren(controls, filterHelp, summary, content);
    let state, limit = PAGE_SIZE;

    function parseState() {
      const params = new URLSearchParams(location.hash.slice(1));
      let focus = params.get("focus") || "";
      const relation = own(edges, params.get("relation"));
      let source = own(sources, params.get("source"))?.id || "";
      let study = own(data.studies, params.get("study")) ? params.get("study") : "";
      if (source && study) study = "";
      if (!own(nodes, focus)) focus = relation?.from || "";
      if (relation && focus !== relation.from && focus !== relation.to) focus = relation.from;
      if (!focus && !source && !study) focus = own(nodes, DEFAULT) ? DEFAULT : nodeList[0]?.id || "";
      return {
        focus, source, study, relation: relation?.id || "",
        evidence: own(data.evidence_labels, params.get("evidence")) ? params.get("evidence") : "",
        type: [...kind.options].some(o => o.value === params.get("type")) ? params.get("type") : "",
        year: /^\d{4}$/.test(params.get("year") || "") ? params.get("year") : ""
      };
    }
    function move(next) {
      const target = hash(next);
      if (location.hash === target) render(false);
      else location.hash = target;
    }
    function setChoices() {
      const search = query.value.trim().toLocaleLowerCase("de");
      const matches = nodeList.filter(n =>
        [n.name, n.id, n.type, ...n.countries].join(" ").toLocaleLowerCase("de").includes(search));
      choices.replaceChildren(...matches.map(n => option(n.id, n.name + " · " + n.type.replaceAll("_", " "))));
      if (matches.some(n => n.id === state?.focus)) choices.value = state.focus;
      else if (matches.length) choices.selectedIndex = 0;
      choose.disabled = !matches.length;
    }
    function nodeLink(id, cls, next = {}) {
      return link(label(id), hash({ ...state, relation: "", focus: id, ...next }), cls);
    }
    function sourceList(parent, ids) {
      if (!ids?.length) return;
      const list = el("ul", undefined, "mv-atlas-references");
      for (const id of ids) {
        const source = own(sources, id);
        if (!source) continue;
        const item = el("li");
        item.append(link(source.title, source.url),
          el("small", [source.institution, source.date, "Stufe " + source.tier,
            source.primary ? "Primärquelle" : "Forschungsquelle", source.locator].filter(Boolean).join(" · ")));
        item.append(link("Weitere Relationen dieser Quelle", hash({source: id}), "mv-atlas-context-link"));
        list.append(item);
      }
      parent.append(list);
    }
    function section(parent, title) {
      const box = el("section", undefined, "mv-atlas-panel");
      box.append(el("h3", title));
      parent.append(box);
      return box;
    }
    function details(parent, title, values) {
      if (!values?.length) return;
      const box = el("details");
      box.append(el("summary", title));
      const list = el("ul");
      for (const value of values) {
        const item = el("li");
        if (typeof value === "string") item.textContent = value;
        else {
          const source = own(sources, value.source);
          if (source) item.append(link(source.title, source.url), document.createTextNode(" – "));
          item.append(document.createTextNode([value.directness, value.locator, value.note, value.text].filter(Boolean).join(" · ")));
        }
        list.append(item);
      }
      box.append(list);
      parent.append(box);
    }
    function claimList(parent, ids) {
      for (const id of ids || []) {
        const claim = own(data.claims, id);
        if (!claim) continue;
        const box = el("details");
        box.append(el("summary", evidence(claim.evidence_level) + " · " + claim.text),
          el("p", claim.classification + " · " + id),
          link("Vollständige Claim-Prüfung in der Fallakte", claim.url));
        sourceList(box, claim.sources);
        details(box, "Stützende Befunde", claim.evidence);
        details(box, "Gegenbelege", claim.counterevidence);
        details(box, "Alternativerklärungen", claim.alternatives);
        details(box, "Beweislücken", claim.missing_evidence);
        if (claim.scope) {
          box.append(el("p", "Trägt: " + (claim.scope.supports || "")),
            el("p", "Trägt nicht: " + (claim.scope.does_not_support || "")));
        }
        if (claim.falsification) box.append(el("p", "Falsifikation: " + claim.falsification));
        parent.append(box);
      }
    }
    function studyList(parent, names) {
      const unique = [...new Set(names)];
      if (!unique.length) return;
      const box = section(parent, "Verknüpfte Forschungsstudien");
      const list = el("ul");
      for (const name of unique.sort()) {
        const study = own(data.studies, name);
        if (!study) continue;
        const item = el("li");
        item.append(link(study.title, study.url),
          document.createTextNode(" · "), link("Netzwerkzuordnung", hash({study: name})));
        list.append(item);
      }
      box.append(list);
    }
    function relationDetails(parent, edge) {
      const box = section(parent, "Ausgewählte Beziehung");
      const heading = el("h4", label(edge.from) + " → " + label(edge.to));
      heading.tabIndex = -1;
      box.append(heading, el("p", edge.label), el("p", evidence(edge.evidence_level) +
        " · " + periodLabel(edge.period) + " · " + edge.id),
        link("In der vollständigen Relationstabelle öffnen", edge.url));
      const sourceBox = section(box, "Quellen und Fundstellen");
      sourceList(sourceBox, edge.sources);
      if (edge.claim_ids.length) claimList(section(box, "Explizit zugeordnete Claims"), edge.claim_ids);
      else box.append(el("p", "Keine zusätzliche Claim-ID zu dieser Relation registriert; die oben verlinkten Quellen bleiben maßgeblich."));
      studyList(box, edge.studies);
    }
    function nodeContext(parent, node, relations) {
      if (node.notes) parent.append(el("p", node.notes));
      if (node.url) parent.append(link("Fallakte öffnen", node.url, "md-button"));
      if (node.countries?.length) parent.append(el("p", "Länder: " + node.countries.join(", ")));
      if (node.cases?.some(id => id !== node.id)) {
        const box = section(parent, "Fallzuordnungen (keine zusätzlichen Relationskanten)");
        for (const id of node.cases.filter(id => id !== node.id)) {
          const item = own(data.cases, id);
          if (item) {
            const row = el("p");
            row.append(link(item.name, item.url), document.createTextNode(" · "),
              link("Atlas-Fokus", hash({focus:id})));
            box.append(row);
          }
        }
      }
      if (node.type === "case") {
        if (node.mechanisms.length) parent.append(el("p", "Mechanismen: " +
          node.mechanisms.map(id => own(data.mechanisms, id) || id).join(" · ")));
        if (node.actors.length) {
          const box = section(parent, "In der Fallakte registrierte Akteure");
          for (const id of node.actors) {
            const row = el("p");
            row.append(nodeLink(id, "", {source: "", study: ""}));
            box.append(row);
          }
        }
        if (node.claims.length) claimList(section(parent, "Bewertete Claims der Fallakte"), node.claims);
        if (node.sources.length) sourceList(section(parent, "Registrierte Fallquellen"), node.sources);
      }
      studyList(parent, relations.flatMap(edge => edge.studies));
    }

    function render(focusHeading = false) {
      const selected = own(edges, state.relation);
      const focus = own(nodes, state.focus);
      const source = own(sources, state.source);
      const study = own(data.studies, state.study);
      let scoped = focus ? adjacent.get(focus.id) : allEdges;
      if (source) scoped = scoped.filter(edge => edge.sources.includes(source.id));
      if (study) scoped = scoped.filter(edge => study.relations.includes(edge.id));
      const filtered = scoped.filter(edge =>
        (!state.evidence || edge.evidence_level === state.evidence) &&
        (!state.type || edge.type === state.type) && matchesYear(edge, state.year));
      const ordered = sorted(filtered, e => label(e.from === focus?.id ? e.to : e.from));
      summary.textContent = ordered.length + " von " + scoped.length + " Beziehungen im gewählten Ausschnitt" +
        " · " + allEdges.length + " Relationen insgesamt";
      content.replaceChildren();
      if (source || study) {
        const context = section(content, source ? "Quellenfokus" : "Studienfokus");
        context.append(link(source ? source.title : study.title, (source || study).url),
          document.createTextNode(" · "), link("Kontextfilter entfernen", hash({...state, source:"", study:"", relation:""})));
        if (focus) context.append(link("Alle Relationen im Kontext", hash({...state, focus:"", relation:""})));
      }
      const main = el("div", undefined, "mv-atlas-layout" + (selected ? " mv-atlas-selected" : ""));
      const graph = el("section", undefined, "mv-atlas-panel");
      const pane = el("div", undefined, "mv-atlas-details");
      const hub = el("h2", focus ? focus.name : "Beziehungen im Kontext", "mv-atlas-hub");
      hub.tabIndex = -1;
      graph.append(hub);
      if (focus) graph.append(el("p", focus.type.replaceAll("_", " ") + " · " + focus.id, "mv-atlas-hint"));
      const fan = el("div", undefined, "mv-atlas-fan");
      fan.setAttribute("aria-label", "Direkte dokumentierte Beziehungen");
      const visible = ordered.slice(0, limit);
      for (const edge of visible) {
        const row = el("div", undefined, "mv-atlas-row");
        const incoming = focus && edge.to === focus.id && edge.from !== focus.id;
        const edgeLink = link((incoming ? "← " : "→ ") + edge.label,
          hash({...state, focus: focus?.id || edge.from, relation: edge.id}), "mv-atlas-edge");
        edgeLink.dataset.evidence = edge.evidence_level;
        edgeLink.append(el("small", evidence(edge.evidence_level) + " · " + periodLabel(edge.period)));
        edgeLink.setAttribute("aria-label", label(edge.from) + " → " + label(edge.to) + ": " + edge.label + ", " + evidence(edge.evidence_level));
        if (selected?.id === edge.id) edgeLink.setAttribute("aria-current", "true");
        if (!focus) row.append(nodeLink(edge.from, "mv-atlas-node"));
        row.append(edgeLink, nodeLink(incoming ? edge.from : edge.to, "mv-atlas-node"));
        fan.append(row);
      }
      if (!visible.length) fan.append(el("p", "Keine dokumentierte Beziehung mit diesen Filtern. Fall- und Studienzuordnungen können dennoch vorhanden sein."));
      graph.append(fan);
      if (ordered.length > visible.length) {
        const more = el("button", "Weitere " + Math.min(PAGE_SIZE, ordered.length - visible.length) + " Beziehungen anzeigen", "md-button");
        more.type = "button";
        more.addEventListener("click", () => {
          const index = limit;
          limit += PAGE_SIZE;
          render();
          content.querySelectorAll(".mv-atlas-edge")[index]?.focus();
        });
        graph.append(more);
      }
      if (selected) {
        if (!filtered.some(e => e.id === selected.id)) {
          pane.append(el("p", "Die direkt verlinkte Relation liegt außerhalb des aktuellen Filters."));
        }
        relationDetails(pane, selected);
      } else if (focus) {
        nodeContext(pane, focus, scoped);
      }
      main.append(graph, pane);
      content.append(main);
      if (focusHeading) {
        const target = selected ? pane.querySelector("h4") : hub;
        target?.focus();
      }
    }
    function readHash(focusHeading = false) {
      const previous = state;
      state = parseState();
      if (!previous || previous.focus !== state.focus || previous.source !== state.source ||
          previous.study !== state.study || previous.evidence !== state.evidence ||
          previous.type !== state.type || previous.year !== state.year) limit = PAGE_SIZE;
      // Changing only the edge should keep the existing list expanded.
      level.value = state.evidence;
      kind.value = state.type;
      year.value = state.year;
      if (!previous || previous.focus !== state.focus) {
        query.value = "";
        setChoices();
      }
      render(focusHeading && Boolean(previous) && (
        previous.focus !== state.focus || previous.relation !== state.relation ||
        previous.source !== state.source || previous.study !== state.study
      ));
    }
    query.addEventListener("input", setChoices);
    controls.addEventListener("submit", event => {
      event.preventDefault();
      if (choices.value) move({...state, focus: choices.value, relation: "", source: "", study: ""});
    });
    function updateFilters() {
      if (!year.checkValidity()) return;
      move({...state, evidence: level.value, type: kind.value, year: year.value, relation: ""});
    }
    for (const control of [level, kind, year]) control.addEventListener("change", updateFilters);
    activeView = {root, readHash, lastHash: location.hash};
    readHash();
  }
  async function initialize() {
    const root = document.getElementById("mv-atlas");
    if (!root || root === activeRoot) return;
    activeRoot = root;
    activeView = null;
    root.textContent = "Forschungsatlas wird geladen …";
    try {
      const response = await fetch(root.dataset.index, {credentials: "same-origin"});
      if (!response.ok) throw new Error("Index nicht erreichbar");
      const data = await response.json();
      if (data.schema !== "machtverflechtungen-atlas.v1") throw new Error("Unbekanntes Indexformat");
      if (root !== document.getElementById("mv-atlas")) return;
      init(root, data);
    } catch (error) {
      if (root !== document.getElementById("mv-atlas")) return;
      root.textContent = "Die interaktive Ansicht konnte nicht geladen werden. Die statischen Forschungswege unten bleiben verfügbar.";
      console.error("Forschungsatlas:", error);
    }
  }
  // Material instant navigation can emit popstate without a native hashchange.
  // Both event types may also arrive for the same URL: render only once.
  function handleNavigation() {
    if (activeView?.root !== document.getElementById("mv-atlas")) return;
    if (activeView.lastHash === location.hash) return;
    activeView.lastHash = location.hash;
    activeView.readHash(true);
  }
  window.addEventListener("hashchange", handleNavigation);
  window.addEventListener("popstate", handleNavigation);
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initialize, {once:true});
  } else initialize();
  if (typeof document$ !== "undefined" && document$?.subscribe) document$.subscribe(initialize);
})();
