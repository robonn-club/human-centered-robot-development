// Remember ticked cards in this browser only. Nothing is sent anywhere.
(function () {
  var boxes = document.querySelectorAll(".task-list-item input[type=checkbox]");

  // A tick belongs to the card heading above it, so reordering cards keeps it.
  function cardId(box) {
    var node = box.closest("ul");
    while (node && node.tagName !== "H2") node = node.previousElementSibling;
    return node ? node.id : "";
  }

  boxes.forEach(function (box) {
    var id = cardId(box);
    if (!id) return;

    // Let a tap on the words tick the box too; the box alone is a small target.
    box.closest("li").addEventListener("click", function (event) {
      if (!event.target.closest("input, label, a")) box.click();
    });
    var key = "robonn-ticks:" + location.pathname + "#" + id;
    try {
      box.checked = localStorage.getItem(key) === "1";
      box.addEventListener("change", function () {
        if (box.checked) localStorage.setItem(key, "1");
        else localStorage.removeItem(key);
      });
    } catch (error) {
      // Storage is blocked: the boxes still tick, they just are not kept.
    }
  });
})();
