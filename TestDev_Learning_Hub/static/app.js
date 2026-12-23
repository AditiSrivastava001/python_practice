const searchInput = document.querySelector("#topic-search");
const filterButtons = document.querySelectorAll(".filter-button");
const topicCards = document.querySelectorAll(".topic-card");
const emptyState = document.querySelector("#empty-state");

if (searchInput && topicCards.length) {
    let activeCategory = "all";

    const updateTopics = () => {
        const query = searchInput.value.trim().toLowerCase();
        let visibleCount = 0;

        topicCards.forEach((card) => {
            const matchesCategory =
                activeCategory === "all" || card.dataset.category === activeCategory;
            const matchesSearch = card.dataset.search.toLowerCase().includes(query);
            const isVisible = matchesCategory && matchesSearch;

            card.hidden = !isVisible;
            if (isVisible) visibleCount += 1;
        });

        emptyState.hidden = visibleCount > 0;
    };

    searchInput.addEventListener("input", updateTopics);

    filterButtons.forEach((button) => {
        button.addEventListener("click", () => {
            activeCategory = button.dataset.category;
            filterButtons.forEach((filter) => {
                const isActive = filter === button;
                filter.classList.toggle("active", isActive);
                filter.setAttribute("aria-pressed", String(isActive));
            });
            updateTopics();
        });
    });

    document.addEventListener("keydown", (event) => {
        if (event.key === "/" && !["INPUT", "TEXTAREA"].includes(document.activeElement.tagName)) {
            event.preventDefault();
            searchInput.focus();
        }
    });
}
