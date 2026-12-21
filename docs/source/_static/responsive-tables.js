document.addEventListener("DOMContentLoaded", () => {
  for (const table of document.querySelectorAll(".bd-article table")) {
    const header = table.tHead;
    if (!header || header.rows.length !== 1) continue;

    const columns = [...header.rows[0].cells];
    const bodies = [...table.tBodies];
    const rows = bodies.flatMap((body) => [...body.rows]);
    if (columns.length < 2 || !rows.length || table.tFoot ||
        columns.some((cell) => cell.tagName !== "TH" || cell.colSpan !== 1) ||
        rows.some((row) => row.cells.length !== columns.length ||
          [...row.cells].some((cell) => cell.colSpan !== 1 || cell.rowSpan !== 1))) continue;

    // Keep table semantics when narrow-screen styles change the display of its rows.
    table.setAttribute("role", "table");
    for (const group of [header, ...bodies]) group.setAttribute("role", "rowgroup");
    header.rows[0].setAttribute("role", "row");
    for (const column of columns) {
      column.setAttribute("scope", "col");
      column.setAttribute("role", "columnheader");
    }

    for (const row of rows) {
      row.setAttribute("role", "row");
      [...row.cells].forEach((cell, index) => {
        cell.setAttribute("role", cell.tagName === "TH" ? "rowheader" : "cell");
        const label = document.createElement("span");
        label.className = "reopt-table-label";
        label.setAttribute("aria-hidden", "true");
        label.textContent = columns[index].textContent.trim();
        cell.prepend(label);
      });
    }
    table.classList.add("reopt-stacked-table");
  }
});
