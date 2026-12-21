// DOM Element References
const moviesGrid = document.getElementById("movies-grid"); 
const watchlistCount = document.getElementById("watchlist-count");
const addMovieForm = document.getElementById("add-movie-form");
const movieTitleInput = document.getElementById("movie-title-input");
const feedbackMessage = document.getElementById("feedback-message");
const checkBtn = document.getElementById("check-btn");

//all the elements needed for the settings section
const settingsToggleBtn = document.getElementById("settings-toggle-btn");
const settingsSection = document.getElementById("settings-section");
const closeSettingsBtn = document.getElementById("close-settings-btn");
const saveSettingsBtn = document.getElementById("save-settings-btn"); 
const regionSelect = document.getElementById("region-select");
const settingsFeedback = document.getElementById("settings-feedback");
  
// Load movies when the page opens
document.addEventListener("DOMContentLoaded", () => {
  fetchMovies();
});


// defines what happens when settings is clicked 
settingsToggleBtn.addEventListener("click", async() => {
    loadSettings();
    settingsSection.classList.toggle("hidden");
})


async function closeSettings(){
    settingsSection.classList.add("hidden");
}

closeSettingsBtn.addEventListener("click", () => {
    closeSettings();
 });

// fetches saved settings and updates the form
async function loadSettings(){
   try{
        const response = await fetch("/settings", {
            method: "GET"
        });

        const settings = await response.json();
       
        //update the labels
        regionSelect.value = settings["region"]

        const checkboxes = document.querySelectorAll("#services-checkboxes input");
        
        // turns checkbox on or off based on the service
        checkboxes.forEach(box => {
            box.checked = settings.available_services.includes(box.value);
        })
        
    }
    catch(error){
        console.error("Error loading movies:", error);
        moviesGrid.innerHTML = `<p class="empty-state">Failed to load movies.</p>`;
    }
}


// saves updated settings and re-checks the watchlist
saveSettingsBtn.addEventListener("click", async (e) => {
    const checkboxes = document.querySelectorAll("#services-checkboxes input");
    const services = Array.from(checkboxes).filter(el => el.checked).map(el => el.value);
    

    newSettings = {
        region: regionSelect.value,
        available_services: services
    }
    //to-do: add the notification_target option in settings

    try{
        const response = await fetch("/settings", {
            method: "PUT",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(newSettings)
        }); 

        //re-check the movies now that settings have been updated. 
        await fetch("/check?after_setting_update=true", { method: "POST" });         
        await fetchMovies(); 

        // close the settings when it's done
        closeSettings();

          
    }
    catch (error) {
        console.error("Error loading movies:", error);
        moviesGrid.innerHTML = `<p class="empty-state">Failed to load movies.</p>`;
    }
    
 });

// to-do :  
// 3. type-ahead when you're searching for movies


// done:
//2. the checkboxes of the different services needs to be sourced and updated
// 1. when i save preferences, immediately close the settings section
// it should also update the settings using put.
// 2. when I change preferences, the movies should be rechecked based on the updated preferences,
// even if they're considered available already because they mioght not be anymore
// 4. Should automatically check when the movie is added at first, instead of the extra step


// using the GET /movies
async function fetchMovies() {
    try{
        const data = await fetch("/movies");
        const movies = await data.json();

        if (movies.length === 0) {
          moviesGrid.innerHTML = `<p class="empty-state">Your watchlist is empty. Add a movie above!</p>`; 
          return;
        }

        //updates the number of movies in the watchlist
        if(movies.length > 1){
            watchlistCount.textContent = `${movies.length} movies`;
        }
        else{
            watchlistCount.textContent = `${movies.length} movie`;
        }


        // making a card for each movie
        moviesGrid.innerHTML = movies.map(movie => { 
          const isAvailable = movie.status === "available";
          const statusClass = isAvailable ? "available" : "pending"; 
          const statusLabel = isAvailable ? "Available Now" : "Pending";
  
          // Render streaming service badges if found
          const servicesHtml = movie.streaming_service &&         
          movie.streaming_service.length > 0 
            ? `<div class="services-list">${movie.streaming_service.map(s => {
                // renders clickable service logo if available, otherwise falls back to text pill
                if (typeof s === "string" || !s.logo_url) {
                  const label = typeof s === "string" ? s : s.name;
                  return `<span class="service-pill">${label}</span>`;
                }
                return `
                  <a class="service-link" href="${s.link || "#"}" target="_blank" rel="noopener noreferrer" title="${s.name}">
                    <img class="service-logo" src="${s.logo_url}" alt="${s.name}" />
                  </a>
                `;
              }).join("")}</div>`
            : `<span class="movie-year">Not streaming on your services 
            yet</span>`; 
            
        
          return `
            <div class="movie-card"> 
              <div class="card-top">
                <div>
                  <h3 class="movie-title">${movie.title}</h3> 
                  <p class="movie-year">${movie.release_year || "Unknown Year"}</p>
                </div>
                <button class="btn-delete" onclick="deleteMovie(${movie.id})" title="Delete movie">&times;</button> 
              </div>
              <div class="card-bottom"> 
                <span class="status-badge ${statusClass}">${statusLabel} </span> ${servicesHtml} 
              </div>
            </div>
          `;
        }).join("");
    }

    catch (err) {
        console.error("Error loading movies:", err);
        moviesGrid.innerHTML = `<p class="empty-state">Failed to load movies.</p>`;
    }
}


// deletes movie from db and refreshes the list
async function deleteMovie(movie_id){
    try{
        const response = await fetch(`/movies/${movie_id}`, {
            method: "DELETE"
        }); 

        await fetchMovies();
    }
    catch(error){
        console.error("Error loading movies:", error);
        moviesGrid.innerHTML = `<p class="empty-state">Failed to load movies.</p>`;
    }
}





// intercepts movie search that the api is called instead of the whole page getting reloaded
addMovieForm.addEventListener("submit", async (e) => {
    e.preventDefault();

    const movie = movieTitleInput.value.trim();
    try{
        const response = await fetch("/movies", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ title: movie }) 
        }); 

        if (response.ok) {
            movieTitleInput.value = "";
            await fetchMovies();
        }
        //to-do: pending state 
    }
    catch (error) {
        console.error("Error loading movies:", error);
        moviesGrid.innerHTML = `<p class="empty-state">Failed to load movies.</p>`;
    } 
})

// triggers a manual availability check without sending emails
async function checkMovies(){
    try{
        const response = await fetch("/check", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
        }); 
        
        await fetchMovies();
        //to-do: pending state
    }
    catch(error){
        console.error("Error checking movies:", error);
        moviesGrid.innerHTML = `<p class="empty-state">Failed to load movies.</p>`;
    }
}

// intercepts button click for checking the movies
checkBtn.addEventListener("click", async () => {
    checkMovies();
})

