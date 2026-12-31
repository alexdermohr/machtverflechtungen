/* Browser regression for the built static site, served at its GitHub Pages prefix.
 * Run after mkdocs build: node tests/atlas_browser_smoke.cjs
 * Optional env: PLAYWRIGHT_MODULE, CHROME_EXECUTABLE, SITE_DIR, ATLAS_BASE_URL.
 * ATLAS_BASE_URL tests the deployed site directly (with its trailing slash).
 */
"use strict";
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const http = require("node:http");
const { chromium } = require(process.env.PLAYWRIGHT_MODULE || "playwright");
const site = path.resolve(process.env.SITE_DIR || "site");
const prefix = "/machtverflechtungen/";
const remote = process.env.ATLAS_BASE_URL;
let data;
const types = {".html":"text/html; charset=utf-8", ".js":"text/javascript; charset=utf-8",
  ".css":"text/css; charset=utf-8", ".json":"application/json", ".svg":"image/svg+xml",
  ".woff2":"font/woff2", ".png":"image/png"};
const server = http.createServer((req, res) => {
  const uri = new URL(req.url, "http://localhost").pathname;
  if (!uri.startsWith(prefix)) {res.writeHead(404).end(); return;}
  let file = path.resolve(site, "." + decodeURIComponent(uri.slice(prefix.length - 1)));
  if (!file.startsWith(site + path.sep) && file !== site) {res.writeHead(403).end(); return;}
  if (fs.existsSync(file) && fs.statSync(file).isDirectory()) file = path.join(file, "index.html");
  if (!fs.existsSync(file) || !fs.statSync(file).isFile()) {res.writeHead(404).end(); return;}
  res.writeHead(200, {"Content-Type": types[path.extname(file)] || "application/octet-stream"});
  fs.createReadStream(file).pipe(res);
});
const focus = "ORG-IT-LOGGIA-P2-1970-1981";
const other = "ORG-IT-RIZZOLI-EDITORE-1975-1984";

function fragment(state) {return "#" + new URLSearchParams(state).toString();}
async function main() {
  if (!remote) {
    data = JSON.parse(fs.readFileSync(path.join(site, "assets/atlas-data.json"), "utf8"));
    await new Promise(resolve => server.listen(0, "127.0.0.1", resolve));
  }
  const base = remote ? new URL("./", remote.endsWith("/") ? remote : remote + "/").href : "http://127.0.0.1:" + server.address().port + prefix;
  if (remote) {
    const response = await fetch(base + "assets/atlas-data.json");
    assert.ok(response.ok, "deployed atlas index");
    data = await response.json();
  }
  const related = Object.values(data.relations).filter(e => e.from === focus || e.to === focus);
  const selected = related[0];
  let browser;
  try {
    browser = await chromium.launch({executablePath: process.env.CHROME_EXECUTABLE || undefined});
    const context = await browser.newContext({viewport:{width:1440,height:900}});
    await context.route("**/*", route => route.request().url().startsWith(base) ? route.continue() : route.abort());
    const page = await context.newPage();
    const errors = [];
    page.on("pageerror", e => errors.push(e.message));
    const atlas = base + "generated/atlas/";
    const open = async state => {
      await page.goto(atlas + fragment(state), {waitUntil:"domcontentloaded"});
      await page.locator(".mv-atlas-hub").waitFor();
      if (state.focus) {
        await page.waitForFunction(name => document.querySelector(".mv-atlas-hub")?.textContent === name, data.nodes[state.focus].name);
      }
      if (state.relation) {
        await page.locator(".mv-atlas-details").getByText(state.relation, {exact:false}).first().waitFor();
      }
    };
    // Editorial entry, archive and historical home fragments.
    const article = () => page.locator(".md-content");
    const noOverflow = async name => {
      assert.equal(await article().evaluate(el => el.scrollWidth > el.clientWidth + 2), false, name);
    };
    const legacy = ["themen-im-uberblick", "themen-entdecken-aufschlussreiche-falle-und-verflechtungen",
      "geheimlogen-banken-und-medienmacht", "geheimdienste-politische-gewalt-und-verdeckte-finanzierung",
      "politische-meinungsbildung-und-privilegierter-zugang", "justiz-und-institutionelle-kontrolle",
      "industrie-finanzwirtschaft-und-krieg", "weitere-recherchewege"];
    for (const viewport of [{width:1440,height:900}, {width:390,height:844}]) {
      await page.setViewportSize(viewport);
      await page.goto(base, {waitUntil:"domcontentloaded"});
      await article().getByRole("link", {name:"Konkrete Befunde entdecken",exact:true}).waitFor();
      for (const anchor of legacy) assert.equal(await article().locator("#" + anchor).count(), 1, anchor);
      await noOverflow("editorial homepage " + viewport.width);
      await article().getByRole("link", {name:"Konkrete Befunde entdecken",exact:true}).click();
      await article().getByRole("heading", {name:/^Sechs Fallgeschichten/}).waitFor();
      assert.equal(await article().locator(".mv-story-diagram").count(), 3);
      await noOverflow("editorial stories " + viewport.width);
      const edges = await article().locator(".mv-story-edge").evaluateAll(es => es.map(e => e.href));
      assert.equal(edges.length, 6);
      for (const href of edges) {
        const url = new URL(href);
        const id = new URLSearchParams(url.hash.slice(1)).get("relation");
        const relation = data.relations[id];
        assert.ok(relation, id);
        await page.goto(base + "befunde/", {waitUntil:"domcontentloaded"});
        await article().locator(".mv-story-edge").filter({hasText: /belegt|stark gestützt/}).first().waitFor();
        const edge = article().locator('.mv-story-edge[href*="relation=' + id + '"]');
        assert.equal(await edge.count(), 1);
        await edge.click();
        await page.locator(".mv-atlas-details").getByText(id,{exact:false}).first().waitFor();
        assert.ok(await page.locator(".mv-atlas-details a[href*='quellen/#']").count() > 0, id);
      }
      await page.goto(base, {waitUntil:"domcontentloaded"});
      const theme = article().getByRole("link", {name:"Banken, Geheimlogen und Medien",exact:true});
      await theme.click();
      await article().locator("#geheimlogen-banken-und-medienmacht").waitFor();
      await page.goto(base, {waitUntil:"domcontentloaded"});
      await article().getByRole("link",{name:"Forschungsarchiv",exact:true}).click();
      await article().getByRole("heading",{name:/^Forschungsarchiv/}).waitFor();
      await noOverflow("archive " + viewport.width);
      for (const name of ["Alle Fallakten","Thematisch erschlossene Studien","Quellenkatalog","Forschungsatlas"]) {
        assert.ok(await article().getByRole("link",{name,exact:true}).isVisible(), name);
      }
      await article().getByRole("link",{name:"Fallübergreifende Zusammenhänge",exact:true}).click();
      await article().getByRole("heading",{name:/^Zusammenhänge: Geld, Zugang und Kontrolle/}).waitFor();
      assert.equal(await article().locator(".mv-story-diagram").count(), 7);
      await noOverflow("synthesis " + viewport.width);
      const synthesisEdges = await article().locator(".mv-story-edge").evaluateAll(es => es.map(e => e.href));
      assert.equal(synthesisEdges.length, 24);
      for (const href of synthesisEdges) {
        const id = new URLSearchParams(new URL(href).hash.slice(1)).get("relation");
        const relation = data.relations[id];
        assert.ok(relation && relation.sources.length, id);
        await page.goto(base + "synthese/", {waitUntil:"domcontentloaded"});
        await article().locator('.mv-story-edge[href*="relation=' + id + '"]').click();
        await page.locator(".mv-atlas-details").getByText(id,{exact:false}).first().waitFor();
        assert.ok(await page.locator(".mv-atlas-details a[href*='quellen/#']").count() > 0, id);
      }
      await page.goto(base + "synthese/", {waitUntil:"domcontentloaded"});
      await article().getByRole("link",{name:/Originalquellen und Gegenbefunde: Aufsicht/}).click();
      await article().getByRole("heading",{name:/^Bankaufsicht und Informationsgrenzen/}).waitFor();
      await noOverflow("GAO dossier " + viewport.width);
      for (const [id, source] of [
        ["REL-INT-BCCI-007", "SRC-US-HOUSE-BCCI-HEARING-19910911"],
        ["REL-INT-BCCI-008", "SRC-US-FED-CCAH-ORDER-19810825"]
      ]) {
        await page.goto(base + "quellen/aufsicht-klassifikation-gao-1992-2006/", {waitUntil:"domcontentloaded"});
        const edge = article().locator('a[href*="relation=' + id + '"]');
        assert.equal(await edge.count(), 1, id);
        await edge.click();
        await page.locator(".mv-atlas-details").getByText(id,{exact:false}).first().waitFor();
        const sourceLink = page.locator(".mv-atlas-details a[href*='quellen/#" + source.toLowerCase() + "']").first();
        await sourceLink.waitFor({state:"visible"});
      }
      console.log("BCCI OVERSIGHT BROWSER OK:", viewport.width, "2 documented proceedings and source links");
      console.log("SYNTHESIS BROWSER OK:", viewport.width, synthesisEdges.length, "evidence links and source dossier");
    }
    await page.setViewportSize({width:1440,height:900});
    console.log("EDITORIAL BROWSER OK: entry, 6 diagram relations with sources, legacy anchors, theme and archive routes at 1440px and 390px");
    await page.goto(base, {waitUntil:"domcontentloaded"});
    await article().getByRole("link",{name:"Forschungsatlas öffnen",exact:true}).click();
    await page.locator(".mv-atlas-hub").waitFor();
    await open({focus});
    assert.equal(await page.locator(".mv-atlas-hub").innerText(), data.nodes[focus].name);
    assert.equal(await page.locator(".mv-atlas-edge").count(), related.length);
    await page.locator('.mv-atlas-edge[href*="relation=' + selected.id + '"]').focus();
    await page.keyboard.press("Enter");
    await page.locator(".mv-atlas-details").getByText(selected.id, {exact:false}).first().waitFor();
    await page.locator(".mv-atlas-details").getByText(selected.label, {exact:true}).first().waitFor();
    assert.ok(await page.locator(".mv-atlas-details a[href*='quellen/#']").count() > 0);
    // Material heading tracking used to erase the atlas fragment asynchronously.
    await page.locator(".mv-atlas-details").scrollIntoViewIfNeeded();
    await page.waitForTimeout(1000);
    assert.equal(new URLSearchParams(new URL(page.url()).hash.slice(1)).get("relation"), selected.id);
    const neighbor = selected.from === focus ? selected.to : selected.from;
    await page.locator('.mv-atlas-node[href*="focus=' + neighbor + '"]').first().click();
    await page.waitForFunction(name => document.querySelector(".mv-atlas-hub")?.textContent === name, data.nodes[neighbor].name);
    await page.goBack();
    await page.getByText("Ausgewählte Beziehung", {exact:true}).waitFor();
    // History API navigation does not itself emit hashchange. Material can
    // announce such an update through popstate alone, as observed on Pages.
    // Replace the current history entry to leave the existing back path intact.
    const relationUrl = page.url();
    const neighborUrl = atlas + fragment({focus:neighbor});
    await page.evaluate(url => {
      history.replaceState(history.state, "", url);
      window.dispatchEvent(new PopStateEvent("popstate", {state:history.state}));
    }, neighborUrl);
    await page.waitForFunction(name => document.querySelector(".mv-atlas-hub")?.textContent === name, data.nodes[neighbor].name);
    assert.equal(await page.locator(".mv-atlas-details").getByText("Ausgewählte Beziehung", {exact:true}).count(), 0);
    // Duplicate notification for the already rendered URL must not replace the DOM.
    assert.equal(await page.evaluate(() => {
      const current = document.querySelector(".mv-atlas-hub");
      window.dispatchEvent(new HashChangeEvent("hashchange"));
      return current === document.querySelector(".mv-atlas-hub");
    }), true);
    await page.evaluate(url => {
      history.replaceState(history.state, "", url);
      window.dispatchEvent(new PopStateEvent("popstate", {state:history.state}));
    }, relationUrl);
    await page.getByText("Ausgewählte Beziehung", {exact:true}).waitFor();

    await page.getByRole("link", {name:"Weitere Relationen dieser Quelle"}).first().click();
    await page.getByRole("heading", {name:"Quellenfokus", exact:true}).waitFor();
    assert.ok(page.url().includes("source="));
    await page.locator(".mv-atlas-edge").first().click();
    await page.getByText("Ausgewählte Beziehung", {exact:true}).waitFor();
    assert.ok(page.url().includes("source=") && page.url().includes("focus="));
    await page.locator("#mv-atlas-query").fill("Rizzoli");
    await page.locator("#mv-atlas-focus").selectOption(other);
    await page.getByRole("button", {name:"Fokus öffnen"}).click();
    await page.waitForFunction(name => document.querySelector(".mv-atlas-hub")?.textContent === name, data.nodes[other].name);
    assert.ok(!page.url().includes("source="));
    await page.locator("#mv-atlas-level").selectOption("established");
    await page.waitForFunction(() => location.hash.includes("evidence=established"));
    await page.waitForFunction(() => !document.querySelector(".mv-atlas-edge:not([data-evidence='established'])"));
    await page.locator("#mv-atlas-year").fill("1979");
    await page.locator("#mv-atlas-year").press("Tab");
    await page.waitForFunction(() => location.hash.includes("year=1979"));
    assert.equal(await page.locator("#mv-atlas-year").count(), 1); // no duplicate controls
    // A changed hash precedes the asynchronous render. Wait for the
    // canonical filtered result, not just for the URL to change.
    const expected = Object.values(data.relations).filter(e =>
      (e.from === other || e.to === other) && e.evidence_level === "established" &&
      e.period?.start && Number(String(e.period.start).slice(0, 4)) <= 1979 &&
      Number(String(e.period.end || e.period.start).slice(0, 4)) >= 1979);
    assert.ok(expected.length > 0, "positive shared filter fixture");
    const waitForFiltered = () => page.waitForFunction(ids => {
      const links = [...document.querySelectorAll(".mv-atlas-edge")];
      return links.length === ids.length && links.every(link => {
        const params = new URLSearchParams(link.hash.slice(1));
        return params.get("year") === "1979" && ids.includes(params.get("relation"));
      }) && (ids.length > 0 || document.querySelector(".mv-atlas-fan")?.textContent.includes("Keine dokumentierte Beziehung"));
    }, expected.map(e => e.id));
    await waitForFiltered();
    const shareUrl = page.url();
    const shareEdges = await page.locator(".mv-atlas-edge").evaluateAll(es => es.map(e => e.getAttribute("href")));
    await page.reload();
    await page.locator(".mv-atlas-hub").waitFor();
    await waitForFiltered();
    assert.equal(page.url(), shareUrl);
    assert.deepEqual(await page.locator(".mv-atlas-edge").evaluateAll(es => es.map(e => e.getAttribute("href"))), shareEdges);
    await page.locator("#mv-atlas-query").fill("no-such-actor-xyz");
    assert.equal(await page.getByRole("button",{name:"Fokus öffnen"}).isDisabled(), true);
    await page.locator("#mv-atlas-year").fill("1000");
    await page.locator("#mv-atlas-year").press("Tab");
    await page.waitForFunction(() => location.hash.includes("year=1000"));
    await page.getByText("Keine dokumentierte Beziehung mit diesen Filtern.",{exact:false}).waitFor();
    assert.equal(await page.locator(".mv-atlas-edge").count(), 0);
    // Actual source, claim and study destination anchors, not just generated strings.
    const withClaim = Object.values(data.relations).find(e => e.claim_ids.length);
    await open({focus:withClaim.from, relation:withClaim.id});
    const claim = page.locator(".mv-atlas-details details").first();
    await claim.locator("summary").first().click();
    const claimLink = claim.getByRole("link", {name:"Vollständige Claim-Prüfung in der Fallakte"}).first();
    const claimHref = await claimLink.getAttribute("href");
    const claimTarget = new URL(claimHref, page.url());
    await claimLink.click();
    const anchor = page.locator("[id=" + JSON.stringify(claimTarget.hash.slice(1)) + "]");
    await anchor.waitFor({state:"attached"});
    assert.equal(await anchor.count(), 1);
    const caseId = data.claims[withClaim.claim_ids[0]].case;
    const casePage = new URL(data.cases[caseId].url, atlas).href;
    await page.goto(casePage, {waitUntil:"domcontentloaded"});
    await page.getByRole("link", {name:"Diese Fallakte im Forschungsatlas erkunden"}).click();
    await page.locator(".mv-atlas-hub").waitFor();
    assert.ok(page.url().includes("focus=" + caseId));
    const study = Object.entries(data.studies).find(([,s]) => s.relations.length);
    await page.goto(new URL(study[1].url, atlas).href, {waitUntil:"domcontentloaded"});
    await page.getByRole("link", {name:"Diese Studienbeziehungen im Forschungsatlas erkunden"}).click();
    await page.getByRole("heading", {name:"Studienfokus", exact:true}).waitFor();
    assert.ok(page.url().includes("study="));

    const swartz = data.studies["aaron-swartz-forschungsfinanzierung-justiz-1997-2026.md"];
    assert.ok(swartz, "Swartz study is registered");
    assert.equal(new Set(swartz.relations.filter(id => id.startsWith("REL-US-ASW-"))).size, 38);
    for (const id of swartz.relations) {
      assert.ok(data.relations[id].sources.every(source => data.sources[source]), id);
    }

    // A correct fragment alone does not ensure the reader sees the source.
    await open({focus:"PER-US-ASW-SWARTZ", relation:"REL-US-ASW-RESEARCH"});
    const reportLink = page.locator('.mv-atlas-details a[href*="quellen/#src-us-asw-mit"]').first();
    await reportLink.click();
    await page.waitForFunction(() => {
      const target = document.getElementById("src-us-asw-mit");
      if (!target || location.hash !== "#src-us-asw-mit") return false;
      const y = target.getBoundingClientRect().top;
      return y >= 0 && y < innerHeight - 100;
    });
    const report = article().locator('a[href="https://swartz-report.mit.edu/docs/report-to-the-president.pdf"]').first();
    const box = await report.boundingBox();
    assert.ok(box && box.y >= 0 && box.y + box.height <= page.viewportSize().height);

    // Review regression: distinguish two locators in the same source.
    const locatorClaim = data.claims["CLM-DE-CUMEX-003"];
    await open({focus:locatorClaim.case});
    const locatorBox = page.locator(".mv-atlas-details details").filter({has:page.locator("summary").filter({hasText:locatorClaim.text})}).first();
    await locatorBox.locator(":scope > summary").click();
    for (const [field, title] of [["evidence","Stützende Befunde"],["counterevidence","Gegenbelege"]]) {
      const group = locatorBox.locator("details").filter({has:page.getByText(title,{exact:true})});
      await group.locator("summary").click();
      for (const record of locatorClaim[field].filter(x => x.locator)) {
        assert.ok((await group.innerText()).includes(record.locator), record.locator);
      }
    }
    // A duplicated claim must target its dedicated heading, not its summary.
    for (const id of ["CLM-DE-GEHLEN-003","CLM-DE-OKT-001"]) {
      await page.goto(new URL(data.claims[id].url, atlas).href, {waitUntil:"domcontentloaded"});
      const anchor = page.locator("#claim-" + id.toLowerCase());
      await anchor.waitFor({state:"attached"});
      assert.ok(await anchor.evaluate(el => Boolean(el.closest("h2,h3,h4,h5,h6"))), id);
      await page.waitForFunction(id => {
        const node = document.getElementById("claim-" + id.toLowerCase());
        return node && !node.closest("details:not([open])");
      }, id);
    }

    // The old whole-network Mermaid fence exceeded the browser render limit.
    // Keep a compact focus index and the full source as a non-rendered export.
    await page.goto(base + "generated/network-graph/", {waitUntil:"domcontentloaded"});
    assert.equal(await page.locator(".md-content .mermaid").count(), 0, "no oversized automatic diagram");
    const focusLinks = await page.locator(".md-content a[href*='atlas/#focus=']").evaluateAll(as => as.map(a => a.href));
    assert.ok(focusLinks.length >= 14);
    for (const href of focusLinks) {
      const id = new URLSearchParams(new URL(href).hash.slice(1)).get("focus");
      assert.ok(data.nodes[id], id);
      assert.ok(Object.values(data.relations).some(e => e.from === id || e.to === id), id);
    }
    const exportUrl = await page.getByRole("link", {name:"Vollständiger Mermaid-Quelltext", exact:true}).evaluate(a => a.href);
    const exportResponse = await fetch(exportUrl);
    assert.ok(exportResponse.ok);
    const exportText = await exportResponse.text();
    assert.ok(exportText.startsWith("flowchart LR\n"));
    assert.equal(exportText.split("\n").filter(line => /^    N_[A-Za-z0-9_]+ -->\|/.test(line)).length,
      Object.keys(data.relations).length, "complete graph export");
    await page.locator(".md-content a[href*='atlas/#focus=" + focus + "']").click();
    await page.waitForFunction(name => document.querySelector(".mv-atlas-hub")?.textContent === name, data.nodes[focus].name);
    assert.ok(await page.locator(".mv-atlas-edge").count() > 0);

    // Mobile / dark mode and a full-width graph detail route.
    await page.setViewportSize({width:390,height:844});
    await page.emulateMedia({colorScheme:"dark"});
    await open({focus, relation:selected.id});
    const mobileDetails = page.locator(".mv-atlas-details");
    await mobileDetails.waitFor({state:"visible", timeout:8000}).catch(async error => {
      console.error("mobile detail diagnostics", await page.evaluate(() => {
        const node = document.querySelector(".mv-atlas-details");
        return {url:location.href, count:document.querySelectorAll(".mv-atlas-details").length,
          text:node?.textContent?.slice(0,200), display:node && getComputedStyle(node).display,
          rect:node?.getBoundingClientRect().toJSON(), viewport:innerWidth};
      }));
      throw error;
    });
    const overflow = await page.locator("#mv-atlas").evaluate(el => el.scrollWidth > el.clientWidth + 2);
    assert.equal(overflow, false, "atlas horizontal overflow");
    assert.equal(errors.length, 0, errors.join("\n"));
    await context.close();
    const plain = await browser.newContext({javaScriptEnabled:false, viewport:{width:390,height:844}});
    const fallback = await plain.newPage();
    await fallback.goto(atlas, {waitUntil:"domcontentloaded"});
    assert.ok(await fallback.getByRole("link", {name:"Quellengebundene Relationstabelle", exact:true}).isVisible());
    await fallback.goto(base + "generated/network-graph/", {waitUntil:"domcontentloaded"});
    assert.equal(await fallback.locator(".md-content .mermaid").count(), 0);
    assert.ok(await fallback.getByRole("link", {name:"Vollständiger Mermaid-Quelltext", exact:true}).isVisible());
    assert.ok(await fallback.getByRole("link", {name:"Quellengebundene Relationstabelle", exact:true}).isVisible());
    assert.ok(await fallback.getByRole("link", {name:"Fokusdiagramm", exact:true}).count() >= 14);
    await plain.close();
    console.log("ATLAS BROWSER OK: focus, relation, source/study context, history, filters, claim anchors, case and study links, mobile and no-JS fallback");
  } finally {
    if (browser) await browser.close();
    if (!remote) server.close();
  }
}
main().catch(error => {console.error(error); process.exitCode = 1;});
