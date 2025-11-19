document.addEventListener("DOMContentLoaded", function() {
    const deleteButtons = document.querySelectorAll(".delete-btn");

    deleteButtons.forEach(function(button) {
        button.addEventListener("click", function(event) {
            const confirmed = confirm("Voulez-vous vraiment supprimer cette tâche ?");
            if (!confirmed) {
                event.preventDefault(); 
            }
        });
    });


    // Recherche instantanée
    const searchInput = document.getElementById("search-input");
    const taskRows = document.querySelectorAll(".task-row");
    
    if (searchInput && taskRows.length > 0) {
        searchInput.addEventListener("keyup", function() {
            const filter = searchInput.value.toLowerCase();
            
            taskRows.forEach(row => {
                const text = row.textContent.toLowerCase();
                row.style.display = text.includes(filter) ? "" : "none";
            });
        });
    }


});



