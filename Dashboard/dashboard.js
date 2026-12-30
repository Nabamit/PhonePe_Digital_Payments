/*
  PhonePe Digital Payments dashboard
  Author: Nabamit Dutta

  How this file works:
  1. "filters" remembers what the reader has chosen.
  2. The small functions in part 2 add up the numbers for that choice.
  3. Each draw... function makes one chart.
  4. update() runs after every click and draws the page again.

  The numbers come from dashboard_data.js, which phonepe_analysis.ipynb makes.
*/
"use strict";

/* ---------- 1. Data, colours and filters ---------- */

const DATA = window.PHONEPE;
const STATES = DATA.states;
const DISTRICTS = DATA.districts;

// "2018 Q1" becomes {year: 2018, quarter: 1}
const PERIODS = DATA.periods.map(function (text, index) {
  return { index: index, name: text, year: Number(text.slice(0, 4)), quarter: Number(text.slice(6)) };
});
const YEARS = [2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026];
const REGIONS = ["North", "Central", "East", "West", "South", "North-East"];

const MAIN = "#6a4ce2";
const PALE = "#d3cbf5";
const GREY = "#c9c6d6";
const ORANGE = "#f47230";
const LINE_COLOURS = ["#6a4ce2", "#f47230", "#00b894", "#f2a600"];
const TYPE_COLOURS = { Retail: "#6a4ce2", P2P: "#f47230", Utility: "#00b894" };
const MAP_COLOURS = [[0, "#f1eefc"], [0.25, "#cfc5f7"], [0.5, "#a896ef"], [0.75, "#6a4ce2"], [1, "#35208f"]];

const MEASURES = {
  value: "Value",
  count: "Transactions",
  average: "Avg payment",
  users: "Users",
};

function startFilters() {
  return { measure: "value", year: "All", quarter: "All", region: "All", states: [] };
}

let page = "overview";
let filters = startFilters();
let stateColours = {};       // a chosen state keeps its colour until it is removed

function byId(id) {
  return document.getElementById(id);
}

/* ---------- 2. Functions that add up the numbers ---------- */

// The quarters that match the Year and Quarter slicers
function chosenPeriods() {
  return PERIODS.filter(function (period) {
    const yearFits = filters.year === "All" || period.year === filters.year;
    const quarterFits = filters.quarter === "All" || period.quarter === filters.quarter;
    return yearFits && quarterFits;
  });
}

// The states in the chosen region
function statesInRegion() {
  return STATES.filter(function (state) {
    return filters.region === "All" || state.region === filters.region;
  });
}

// The states that the cards and lines should use
function chosenStates() {
  if (filters.states.length > 0) {
    return STATES.filter(function (state) { return filters.states.includes(state.name); });
  }
  return statesInRegion();
}

function placeName() {
  if (filters.states.length > 0) return filters.states.map(shortName).join(", ");
  if (filters.region !== "All") return filters.region + " region";
  return "India";
}

function timeName() {
  if (filters.year === "All" && filters.quarter === "All") return "2018 Q1 to 2026 Q2";
  if (filters.year === "All") return "Q" + filters.quarter + " of every year";
  if (filters.quarter !== "All") return filters.year + " Q" + filters.quarter;
  return filters.year === 2026 ? "2026 Q1 and Q2" : String(filters.year);
}

// Add one column ("amount", "count", ...) for some places and quarters
function add(places, column, periods) {
  let total = 0;
  for (const place of places) {
    for (const period of periods) {
      total += place[column][period.index] || 0;     // a blank value counts as nothing
    }
  }
  return total;
}

// Users and merchants are running totals, so we read only the last chosen quarter
function latest(places, column, periods) {
  if (periods.length === 0) return 0;
  return add(places, column, [periods[periods.length - 1]]);
}

// The number for the chosen measure
function measureValue(places, periods) {
  if (filters.measure === "value") return add(places, "amount", periods);
  if (filters.measure === "count") return add(places, "count", periods);
  if (filters.measure === "users") return latest(places, "users", periods);
  const payments = add(places, "count", periods);
  return payments > 0 ? add(places, "amount", periods) / payments : null;
}

/* ---------- 3. Functions that write numbers as text ---------- */

function money(rupees) {
  if (rupees >= 1e12) return "₹" + (rupees / 1e12).toFixed(rupees >= 1e13 ? 1 : 2) + " lakh cr";
  if (rupees >= 1e7) return "₹" + Math.round(rupees / 1e7).toLocaleString("en-IN") + " cr";
  return "₹" + Math.round(rupees).toLocaleString("en-IN");
}

function people(number) {
  if (number >= 1e9) return (number / 1e9).toFixed(1) + " bn";
  if (number >= 1e6) return (number / 1e6).toFixed(1) + " M";
  if (number >= 1e4) return (number / 1e3).toFixed(0) + " k";
  return Math.round(number).toLocaleString("en-IN");
}

function measureText(number) {
  if (number === null) return "no data";
  if (filters.measure === "value") return money(number);
  if (filters.measure === "average") return "₹" + Math.round(number).toLocaleString("en-IN");
  return people(number);
}

// A good unit for an axis, for example lakh crore for very large amounts
function axisUnit(largest) {
  if (filters.measure === "average") return { size: 1, name: "rupees" };
  if (filters.measure === "value") {
    if (largest >= 1e12) return { size: 1e12, name: "lakh crore ₹" };
    if (largest >= 1e7) return { size: 1e7, name: "crore ₹" };
    return { size: 1, name: "rupees" };
  }
  if (largest >= 1e9) return { size: 1e9, name: "billion" };
  if (largest >= 1e6) return { size: 1e6, name: "million" };
  if (largest >= 1e3) return { size: 1e3, name: "thousand" };
  return { size: 1, name: "number" };
}

function shortName(name) {
  return name === "Dadra and Nagar Haveli and Daman and Diu" ? "Dadra, NH, Daman, Diu" : name;
}

/* ---------- 4. Small helpers for all charts ---------- */

const FONT = { family: "Segoe UI, Arial, sans-serif", size: 12, color: "#191919" };

function drawChart(id, traces, layout, onClick) {
  const box = byId(id);
  const isNew = !box.data;
  const baseLayout = {
    font: FONT, showlegend: false, autosize: true,
    margin: { l: 46, r: 14, t: 8, b: 26 },
    paper_bgcolor: "white", plot_bgcolor: "white",
    hoverlabel: { font: FONT, bgcolor: "white" },
  };
  Plotly.react(box, traces, Object.assign(baseLayout, layout), { displayModeBar: false, responsive: true });
  if (isNew && onClick) {
    box.on("plotly_click", function (event) { onClick(event.points[0]); });
  }
}

function axis(options) {
  return Object.assign({ gridcolor: "#ecebf1", zeroline: false, automargin: true }, options);
}

// Colour of a bar: the chosen states keep their own colour, the others become pale
function barColour(stateName) {
  if (filters.states.length === 0) return MAIN;
  return stateColours[stateName] || PALE;
}

// A horizontal bar chart. rows = [{name, key, value, text, colour}], biggest first
function drawBars(id, rows, onClick, moreLayout) {
  const list = rows.slice().reverse();                // Plotly draws from the bottom up
  drawChart(id, [{
    type: "bar", orientation: "h",
    y: list.map(function (row) { return row.name; }),
    x: list.map(function (row) { return row.value; }),
    text: list.map(function (row) { return row.text; }),
    customdata: list.map(function (row) { return row.key; }),
    marker: { color: list.map(function (row) { return row.colour; }) },
    textposition: "outside", cliponaxis: false,
    hovertemplate: "%{y}: %{text}<extra></extra>",
  }], Object.assign({
    margin: { l: 10, r: 88, t: 4, b: 6 }, bargap: 0.25,
    xaxis: { visible: false }, yaxis: axis({ showgrid: false, dtick: 1, ticksuffix: " " }),
  }, moreLayout), onClick);
}

function drawMap(id, rows, top, onClick) {
  // Two layers: all states, and an orange border for the chosen states
  function layer(someRows, border, showScale) {
    return {
      type: "choropleth", geojson: DATA.map, featureidkey: "properties.state",
      locations: someRows.map(function (row) { return row.name; }),
      z: someRows.map(function (row) { return row.value; }),
      text: someRows.map(function (row) { return row.name + ": " + row.text; }),
      hovertemplate: "%{text}<extra></extra>",
      zmin: 0, zmax: top, colorscale: MAP_COLOURS, showscale: showScale,
      colorbar: { thickness: 10, len: 0.8, x: 1, outlinewidth: 0, tickfont: { size: 11 } },
      marker: { line: border },
    };
  }
  const chosenRows = rows.filter(function (row) { return filters.states.includes(row.name); });
  drawChart(id, [
    layer(rows, { color: "white", width: 0.6 }, true),
    layer(chosenRows, { color: ORANGE, width: 2.5 }, false),
  ], {
    margin: { l: 0, r: 0, t: 0, b: 0 },
    geo: { visible: false, bgcolor: "white", projection: { type: "mercator" },
           lonaxis: { range: [67.5, 98] }, lataxis: { range: [6, 37.5] } },
  }, onClick);
}

// Lines over all quarters: one line for each chosen state, or one line for the whole place
function drawLines(id, getValue, getText, yTitleTicks, onClick) {
  let groups = [{ name: placeName(), places: chosenStates(), colour: MAIN }];
  if (filters.states.length > 1) {
    groups = filters.states.map(function (name) {
      return {
        name: shortName(name), colour: stateColours[name],
        places: STATES.filter(function (state) { return state.name === name; }),
      };
    });
  }
  const periods = PERIODS.filter(function (period) {
    return filters.quarter === "All" || period.quarter === filters.quarter;
  });
  const traces = groups.map(function (group) {
    const values = periods.map(function (period) { return getValue(group.places, period); });
    return {
      type: "scatter", mode: "lines+markers", name: group.name,
      x: periods.map(function (period) { return period.name; }),
      y: values, text: values.map(getText),
      line: { color: group.colour, width: 2.5 },
      // the quarters of the chosen year get bigger points
      marker: { color: group.colour, size: periods.map(function (period) { return period.year === filters.year ? 9 : 4; }) },
      hovertemplate: groups.length > 1 ? "%{text}" : "%{text}<extra></extra>",
    };
  });
  const several = groups.length > 1;
  drawChart(id, traces, {
    hovermode: "x unified", showlegend: several,
    legend: { orientation: "h", x: 0, y: 1.02, yanchor: "bottom" },
    margin: { l: 46, r: 14, t: several ? 26 : 8, b: 26 },
    xaxis: axis({ showgrid: false, type: "category", tickvals: periods.filter(function (period, index) {
      return filters.quarter !== "All" || period.quarter === 1;
    }).map(function (period) { return period.name; }) }),
    yaxis: axis(Object.assign({ rangemode: "tozero" }, yTitleTicks)),
  }, onClick);
}

/* ---------- 5. Page 1: Overview ---------- */

function drawCards() {
  const places = chosenStates();
  const periods = chosenPeriods();
  const value = add(places, "amount", periods);
  const payments = add(places, "count", periods);
  const users = latest(places, "users", periods);
  const merchants = latest(places, "merchants", periods);
  const lastPeriod = periods.length > 0 ? periods[periods.length - 1].name : "";

  const cards = [
    ["Value", periods.length ? money(value) : "–"],
    ["Transactions", periods.length ? people(payments) : "–"],
    ["Average payment", payments ? "₹" + Math.round(value / payments).toLocaleString("en-IN") : "–"],
    ["Users, " + lastPeriod, users ? people(users) : "–"],
    ["Merchants, " + lastPeriod, merchants ? people(merchants) : "–"],
    ["Users per merchant", merchants ? (users / merchants).toFixed(1) : "–"],
  ];
  byId("cards").innerHTML = cards.map(function (card) {
    return '<div class="card"><span>' + card[0] + "</span><b>" + card[1] + "</b></div>";
  }).join("");
}

function stateRows() {
  const periods = chosenPeriods();
  const rows = statesInRegion().map(function (state) {
    const value = measureValue([state], periods);
    return { name: state.name, key: state.name, value: value, text: measureText(value), colour: barColour(state.name) };
  });
  return rows.filter(function (row) { return row.value !== null; })
             .sort(function (a, b) { return b.value - a.value; });
}

// The 10 biggest rows. A chosen state is always shown, even when it is not in the top 10
function topTen(rows) {
  const hidden = rows.slice(10).filter(function (row) { return filters.states.includes(row.key); });
  return rows.slice(0, 10 - hidden.length).concat(hidden).map(function (row) {
    return Object.assign({}, row, { name: shortName(row.name) });
  });
}

function drawOverview() {
  const label = MEASURES[filters.measure] === "Avg payment" ? "Average payment" : MEASURES[filters.measure];
  const rows = stateRows();
  const top = rows.length ? rows[0].value : 1;

  const mapUnit = axisUnit(top);
  byId("mapTitle").textContent = label + " by state, " + timeName();
  byId("mapNote").textContent = "In " + mapUnit.name + ". Click a state to filter all charts";
  const mapRows = rows.map(function (row) { return Object.assign({}, row, { value: row.value / mapUnit.size }); });
  drawMap("mapPlot", mapRows, top / mapUnit.size, function (point) { toggleState(point.location); });

  byId("topTitle").textContent = "Top 10 states: " + label.toLowerCase();
  drawBars("topPlot", topTen(rows), function (point) { toggleState(point.customdata); });

  let highest = 0;                                    // the highest point of all lines
  const lineGroups = filters.states.length > 1 ? chosenStates().map(function (state) { return [state]; }) : [chosenStates()];
  lineGroups.forEach(function (places) {
    PERIODS.forEach(function (period) { highest = Math.max(highest, measureValue(places, [period]) || 0); });
  });
  const lineUnit = axisUnit(highest);
  byId("trendTitle").textContent = label + " by quarter: " + placeName();
  byId("trendNote").textContent = "In " + lineUnit.name + ". Click a point to choose that quarter";
  drawLines("trendPlot",
    function (places, period) {
      const value = measureValue(places, [period]);
      return value === null ? null : value / lineUnit.size;
    },
    function (value) { return value === null ? "no data" : measureText(value * lineUnit.size); }, {},
    function (point) {
      const period = PERIODS.find(function (item) { return item.name === point.x; });
      const isSame = filters.year === period.year && filters.quarter === period.quarter;
      filters.year = isSame ? "All" : period.year;
      filters.quarter = isSame ? "All" : period.quarter;
      update();
    });

  drawPaymentTypes();

  byId("regionTitle").textContent = label + " by region";
  const periods = chosenPeriods();
  const regionRows = REGIONS.map(function (region) {
    const places = STATES.filter(function (state) { return state.region === region; });
    const value = measureValue(places, periods);
    const isPale = filters.region !== "All" && filters.region !== region;
    return { name: region, key: region, value: value, text: measureText(value), colour: isPale ? PALE : MAIN };
  }).sort(function (a, b) { return b.value - a.value; });
  drawBars("regionPlot", regionRows, function (point) { chooseRegion(point.customdata); });
}

function drawPaymentTypes() {
  const places = chosenStates();
  const columns = { Retail: "retail", P2P: "p2p", Utility: "utility" };
  const traces = Object.keys(columns).map(function (type) {
    const shares = YEARS.map(function (year) {
      const periods = PERIODS.filter(function (period) {
        return period.year === year && (filters.quarter === "All" || period.quarter === filters.quarter);
      });
      const all = add(places, "count", periods);
      return all ? add(places, columns[type], periods) / all * 100 : null;
    });
    return {
      type: "bar", name: type, x: YEARS, y: shares,
      text: shares.map(function (share) { return share === null || share < 9 ? "" : share.toFixed(0); }),
      textposition: "inside", insidetextanchor: "middle", textangle: 0,
      textfont: { color: type === "Retail" ? "white" : "#191919", size: 11 },
      marker: {
        color: TYPE_COLOURS[type], line: { color: "white", width: 1 },
        opacity: YEARS.map(function (year) { return filters.year === "All" || filters.year === year ? 1 : 0.4; }),
      },
      hovertemplate: type + " %{x}: %{y:.1f}%<extra></extra>",
    };
  });
  drawChart("mixPlot", traces, {
    barmode: "stack", bargap: 0.15, showlegend: true,
    legend: { orientation: "h", x: 0, y: 1.02, yanchor: "bottom", traceorder: "normal" },
    margin: { l: 8, r: 8, t: 24, b: 22 },
    xaxis: axis({ showgrid: false, dtick: 1 }), yaxis: { visible: false, range: [0, 100] },
  }, function (point) { chooseYear(Number(point.x)); });
}

/* ---------- 6. Page 2: Growth and districts ---------- */

function drawDistricts() {
  // Growth: the chosen year against the year before, with the same quarters
  const year = filters.year === "All" ? 2025 : filters.year;
  const now = PERIODS.filter(function (period) {
    return period.year === year && (filters.quarter === "All" || period.quarter === filters.quarter);
  });
  const before = PERIODS.filter(function (period) {
    return period.year === year - 1 && now.some(function (item) { return item.quarter === period.quarter; });
  });
  const useCount = filters.measure === "count";
  const column = useCount ? "count" : "amount";
  const word = useCount ? "transactions" : "value";
  const canCompare = now.length > 0 && before.length > 0;

  let rows = [];
  if (canCompare) {
    rows = statesInRegion().map(function (state) {
      const growth = (add([state], column, now) / add([state], column, before) - 1) * 100;
      return { name: shortName(state.name), key: state.name, value: growth, text: growth.toFixed(1) + "%", colour: barColour(state.name) };
    }).sort(function (a, b) { return b.value - a.value; });
  }
  byId("growthTitle").textContent = "Growth in " + word + ", " + (year - 1) + " to " + year;
  const india = canCompare ? (add(STATES, column, now) / add(STATES, column, before) - 1) * 100 : 0;
  byId("growthNote").textContent = canCompare
    ? "India: " + india.toFixed(1) + "%. " + (year === 2026 ? "First half against first half. " : "") + "Click a bar to filter"
    : "No earlier quarter to compare with. Choose another year";
  drawBars("growthPlot", rows, function (point) { toggleState(point.customdata); }, { margin: { l: 10, r: 50, t: 4, b: 6 } });
  // 36 names need small letters
  Plotly.relayout("growthPlot", { "yaxis.tickfont.size": rows.length > 20 ? 10 : 12 });

  // Districts
  const periods = chosenPeriods();
  const label = MEASURES[filters.measure] === "Avg payment" ? "Average payment" : MEASURES[filters.measure];
  const names = chosenStates().map(function (state) { return state.name; });
  const districtRows = DISTRICTS.filter(function (district) { return names.includes(district.state); })
    .map(function (district) {
      const value = measureValue([district], periods);
      const enough = filters.measure !== "average" || add([district], "count", periods) >= 1000;
      return { name: district.name, state: district.state, key: district.state,
               value: enough ? value : null, text: measureText(value),
               colour: filters.states.length > 1 ? stateColours[district.state] : MAIN };
    })
    .filter(function (row) { return row.value; })
    .sort(function (a, b) { return b.value - a.value; });

  drawTree(districtRows, label);

  const top = districtRows.slice(0, 10).map(function (row) {
    return Object.assign({}, row, { name: row.name + " (" + shortName(row.state) + ")" });
  });
  byId("districtTitle").textContent = "Top 10 districts: " + label.toLowerCase() + ", " + timeName();
  let note = districtRows.length + " districts in " + placeName();
  if (filters.measure !== "average" && districtRows.length > 10) {
    const all = districtRows.reduce(function (sum, row) { return sum + row.value; }, 0);
    const best = top.reduce(function (sum, row) { return sum + row.value; }, 0);
    note += ". The top 10 have " + (best / all * 100).toFixed(1) + "% of the total";
  }
  if (filters.measure === "average") note += ". At least 1,000 transactions";
  byId("districtNote").textContent = note;
  drawBars("districtPlot", top, function (point) { toggleState(point.customdata); });
}

// Boxes for the 40 biggest districts, grouped by state
function drawTree(districtRows, label) {
  // An average cannot be shown as a part of a whole, so the boxes then show the value
  const useValue = filters.measure === "average";
  const periods = chosenPeriods();
  let rows = districtRows;
  if (useValue) {
    const names = chosenStates().map(function (state) { return state.name; });
    rows = DISTRICTS.filter(function (district) { return names.includes(district.state); })
      .map(function (district) {
        const value = add([district], "amount", periods);
        return { name: district.name, state: district.state, value: value, text: money(value) };
      }).sort(function (a, b) { return b.value - a.value; });
  }
  rows = rows.slice(0, 40);
  byId("treeTitle").textContent = "The " + rows.length + " largest districts: " + (useValue ? "value" : label.toLowerCase());

  const states = [];
  rows.forEach(function (row) { if (!states.includes(row.state)) states.push(row.state); });
  const stateTotals = states.map(function (name) {
    return rows.filter(function (row) { return row.state === name; })
               .reduce(function (sum, row) { return sum + row.value; }, 0);
  });
  const top = rows.length ? rows[0].value : 1;

  drawChart("treePlot", [{
    type: "treemap", branchvalues: "total",
    ids: states.concat(rows.map(function (row) { return row.state + "/" + row.name; })),
    labels: states.map(shortName).concat(rows.map(function (row) { return row.name; })),
    parents: states.map(function () { return ""; }).concat(rows.map(function (row) { return row.state; })),
    values: stateTotals.concat(rows.map(function (row) { return row.value; })),
    text: states.map(function () { return ""; }).concat(rows.map(function (row) { return row.text; })),
    customdata: states.concat(rows.map(function (row) { return row.state; })),
    texttemplate: "%{label}<br>%{text}", hovertemplate: "%{label}: %{text}<extra></extra>",
    marker: {
      colors: states.map(function () { return "#f6f4fd"; }).concat(rows.map(function (row) { return colourBetween(row.value / top); })),
      line: { color: "white", width: 1.5 },
    },
    pathbar: { visible: false }, tiling: { pad: 1 },
  }], { margin: { l: 0, r: 0, t: 4, b: 4 }, uniformtext: { minsize: 9, mode: "hide" } });

  // A click must filter, not zoom into the box
  const box = byId("treePlot");
  if (!box.hasClick) {
    box.hasClick = true;
    box.on("plotly_treemapclick", function (event) {
      toggleState(event.points[0].customdata);
      return false;
    });
  }
}

// A colour between light violet (0) and dark violet (1)
function colourBetween(share) {
  const light = [225, 218, 250];
  const dark = [106, 76, 226];
  const mixed = light.map(function (start, index) { return Math.round(start + (dark[index] - start) * share); });
  return "rgb(" + mixed.join(",") + ")";
}

/* ---------- 7. Page 3: Users and merchants ---------- */

function drawMerchants() {
  const periods = chosenPeriods();
  const last = periods[periods.length - 1];
  const inIndia = STATES.filter(function (state) { return last && state.merchants[last.index]; });
  const ratioIndia = last ? latest(inIndia, "users", [last]) / latest(inIndia, "merchants", [last]) : 0;

  const rows = statesInRegion().filter(function (state) { return last && state.merchants[last.index]; })
    .map(function (state) {
      const users = state.users[last.index];
      const merchants = state.merchants[last.index];
      return { name: state.name, key: state.name, value: users / merchants,
               text: (users / merchants).toFixed(1) + " users per merchant",
               gap: users / ratioIndia - merchants };
    });
  drawMap("ratioMap", rows, 50, function (point) { toggleState(point.location); });

  const gapRows = rows.map(function (row) {
    return { name: row.name, key: row.key, value: row.gap, text: people(Math.max(0, row.gap)), colour: barColour(row.name) };
  }).filter(function (row) { return row.value > 0; })
    .sort(function (a, b) { return b.value - a.value; });
  byId("gapNote").textContent = last
    ? "India: " + ratioIndia.toFixed(1) + " users per merchant in " + last.name + ". " + gapRows.length + " states are above it"
    : "No data for this choice";
  drawBars("gapPlot", topTen(gapRows), function (point) { toggleState(point.customdata); });

  byId("usersTitle").textContent = "Registered users: " + placeName();
  drawLines("usersPlot",
    function (places, period) { return add(places, "users", [period]) / 1e6; },
    function (value) { return value.toFixed(value < 1 ? 3 : 1) + " million"; }, {}, choosePoint);

  byId("shopsTitle").textContent = "Registered merchants: " + placeName();
  drawLines("shopsPlot",
    function (places, period) { return add(places, "merchants", [period]) / 1e6; },
    function (value) { return value.toFixed(value < 1 ? 3 : 1) + " million"; }, {}, choosePoint);
}

function choosePoint(point) {
  const period = PERIODS.find(function (item) { return item.name === point.x; });
  chooseYear(period.year);
}

/* ---------- 8. Page 4: COVID-19 and seasons ---------- */

function drawCovid() {
  const places = chosenStates();
  const values = PERIODS.map(function (period) { return add(places, "amount", [period]); });

  // Change from the quarter before. We start in 2019, because 2018 is very small
  const shown = PERIODS.filter(function (period) {
    return period.year >= 2019 && (filters.year === "All" || period.year === filters.year)
      && (filters.quarter === "All" || period.quarter === filters.quarter);
  });
  const changes = shown.map(function (period) { return (values[period.index] / values[period.index - 1] - 1) * 100; });
  byId("changeTitle").textContent = "Growth by quarter: " + placeName();
  drawChart("changePlot", [{
    type: "bar", x: shown.map(function (period) { return period.name; }), y: changes,
    text: changes.map(function (change) { return change.toFixed(change > 10 || change < -10 ? 0 : 1); }),
    textposition: "outside", cliponaxis: false, textangle: 0, textfont: { size: 10 },
    marker: { color: shown.map(function (period) { return period.name === "2020 Q2" ? ORANGE : MAIN; }) },
    hovertemplate: "%{x}: %{y:.1f}%<extra></extra>",
  }], { margin: { l: 40, r: 10, t: 18, b: 26 }, bargap: 0.2,
        xaxis: axis({ showgrid: false, type: "category", nticks: 10 }), yaxis: axis({ zeroline: true, zerolinecolor: "#8f8b9e" }) });

  // Share of the year for each quarter
  const fullYears = YEARS.filter(function (year) { return year <= 2025; });
  const shares = fullYears.map(function (year) {
    const rows = PERIODS.filter(function (period) { return period.year === year; });
    const total = add(places, "amount", rows);
    return rows.map(function (period) { return values[period.index] / total * 100; });
  });
  byId("heatTitle").textContent = "Value by quarter and year: " + placeName();
  drawChart("heatPlot", [{
    type: "heatmap", x: ["Q1", "Q2", "Q3", "Q4"], y: fullYears, z: shares, colorscale: MAP_COLOURS,
    zmin: 5, zmax: 45, showscale: false, xgap: 2, ygap: 2, texttemplate: "%{z:.1f}",
    hovertemplate: "%{y} %{x}: %{z:.1f}% of the year<extra></extra>",
  }], { margin: { l: 40, r: 8, t: 6, b: 24 }, xaxis: { showgrid: false }, yaxis: { type: "category", autorange: "reversed", showgrid: false } });

  // Seasonal index: each quarter against the average of the quarters around it
  const season = [1, 2, 3, 4].map(function (quarter) {
    let total = 0;
    for (let year = 2021; year <= 2025; year++) {
      const i = PERIODS.find(function (period) { return period.year === year && period.quarter === quarter; }).index;
      const around = (values[i - 2] / 2 + values[i - 1] + values[i] + values[i + 1] + values[i + 2] / 2) / 4;
      total += values[i] / around * 100;
    }
    return total / 5;
  });
  const farthest = Math.max.apply(null, season.map(function (index) { return Math.abs(index - 100); }));
  byId("seasonTitle").textContent = "Seasonal index: " + placeName();
  drawChart("seasonPlot", [{
    type: "bar", x: ["Q1", "Q2", "Q3", "Q4"], y: season.map(function (index) { return index - 100; }),
    text: season.map(function (index) { return index.toFixed(1); }), textposition: "outside", cliponaxis: false,
    marker: { color: MAIN }, hovertemplate: "%{x}: %{text}<extra></extra>",
  }], { margin: { l: 40, r: 10, t: 8, b: 26 }, bargap: 0.45, xaxis: axis({ showgrid: false }),
        yaxis: axis({ range: [-Math.max(10, farthest * 1.3), Math.max(10, farthest * 1.3)], zeroline: true,
                      zerolinecolor: "#8f8b9e", tickvals: [-10, -5, 0, 5, 10], ticktext: ["90", "95", "100", "105", "110"] }) });

  // Average payment by year
  const averages = YEARS.map(function (year) {
    const periods = PERIODS.filter(function (period) { return period.year === year; });
    return add(places, "amount", periods) / add(places, "count", periods);
  });
  byId("atvTitle").textContent = "Average payment by year: " + placeName();
  drawChart("atvPlot", [{
    type: "bar", x: YEARS, y: averages,
    text: averages.map(function (value) { return Math.round(value).toLocaleString("en-IN"); }),
    textposition: "outside", cliponaxis: false, textangle: 0,
    marker: { color: YEARS.map(function (year) { return filters.year === "All" || filters.year === year ? MAIN : PALE; }) },
    hovertemplate: "%{x}: ₹%{text}<extra></extra>",
  }], { margin: { l: 8, r: 8, t: 20, b: 24 }, bargap: 0.25, xaxis: axis({ showgrid: false, dtick: 1 }),
        yaxis: { visible: false, rangemode: "tozero" } }, function (point) { chooseYear(Number(point.x)); });
}

/* ---------- 9. Slicers ---------- */

function toggleState(name) {
  if (filters.states.includes(name)) {
    filters.states = filters.states.filter(function (item) { return item !== name; });
    delete stateColours[name];
  } else if (filters.states.length < 4) {
    const used = Object.values(stateColours);
    stateColours[name] = LINE_COLOURS.find(function (colour) { return !used.includes(colour); });
    filters.states = filters.states.concat(name);
  }
  update();
}

function chooseYear(year) {
  filters.year = filters.year === year ? "All" : year;      // a second click removes the filter
  if (filters.year === 2026 && filters.quarter > 2) filters.quarter = "All";
  update();
}

function chooseRegion(region) {
  filters.region = filters.region === region ? "All" : region;
  filters.states = [];
  stateColours = {};
  update();
}

// Make a row of buttons. items = [[value, text], ...]
function makeButtons(id, items, isChosen, onClick, isOff) {
  const box = byId(id);
  const oldButtons = Array.from(box.children);
  const focused = oldButtons.indexOf(document.activeElement);
  box.innerHTML = "";
  items.forEach(function (item) {
    const button = document.createElement("button");
    button.type = "button";
    button.textContent = item[1];
    button.setAttribute("aria-pressed", isChosen(item[0]));
    button.disabled = isOff ? isOff(item[0]) : false;
    button.onclick = function () { onClick(item[0]); };
    box.append(button);
  });
  if (focused >= 0) box.children[focused].focus();          // keep the keyboard place
}

function makeStateList() {
  const search = byId("search").value.trim().toLowerCase();
  const names = statesInRegion().map(function (state) { return state.name; }).filter(function (name) {
    return filters.states.includes(name) || name.toLowerCase().includes(search);
  });
  // chosen states come first
  names.sort(function (a, b) {
    return filters.states.includes(b) - filters.states.includes(a) || a.localeCompare(b);
  });
  byId("list").innerHTML = "";
  names.forEach(function (name) {
    const label = document.createElement("label");
    const tick = document.createElement("input");
    tick.type = "checkbox";
    tick.checked = filters.states.includes(name);
    tick.disabled = !tick.checked && filters.states.length >= 4;
    tick.onchange = function () { toggleState(name); };
    label.append(tick, shortName(name));
    if (tick.checked) {
      const square = document.createElement("i");
      square.style.background = stateColours[name];
      label.append(square);
    }
    byId("list").append(label);
  });
}

function makeSlicers() {
  makeButtons("pages",
    [["overview", "Overview"], ["districts", "Growth and districts"], ["merchants", "Users and merchants"], ["covid", "COVID-19 and seasons"]],
    function (name) { return name === page; },
    function (name) { page = name; update(); });

  makeButtons("measure", Object.entries(MEASURES),
    function (name) { return name === filters.measure; },
    function (name) { filters.measure = name; update(); },
    function () { return page === "merchants" || page === "covid"; });   // these pages have fixed measures

  makeButtons("year", [["All", "All"]].concat(YEARS.map(function (year) { return [year, String(year)]; })),
    function (year) { return year === filters.year; },
    function (year) { if (year === "All") filters.year = "All"; else if (filters.year !== year) { chooseYear(year); return; } update(); });

  makeButtons("quarter", [["All", "All"], [1, "Q1"], [2, "Q2"], [3, "Q3"], [4, "Q4"]],
    function (quarter) { return quarter === filters.quarter; },
    function (quarter) { filters.quarter = quarter; update(); },
    function (quarter) { return filters.year === 2026 && quarter > 2; });

  byId("region").value = filters.region;
  makeStateList();
}

/* ---------- 10. Draw everything ---------- */

const DRAW_PAGE = { overview: drawOverview, districts: drawDistricts, merchants: drawMerchants, covid: drawCovid };

function update() {
  makeSlicers();
  Object.keys(DRAW_PAGE).forEach(function (name) { byId(name).hidden = name !== page; });
  drawCards();
  DRAW_PAGE[page]();
}

["All"].concat(REGIONS).forEach(function (region) {
  byId("region").add(new Option(region === "All" ? "All regions" : region, region));
});
byId("region").onchange = function (event) {
  filters.region = event.target.value;
  filters.states = [];
  stateColours = {};
  update();
};
byId("search").oninput = makeStateList;
byId("clear").onclick = function () {
  filters = startFilters();
  stateColours = {};
  byId("search").value = "";
  update();
};

update();
