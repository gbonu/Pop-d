// DOM Element References
const moviesGrid = document.getElementById("movies-grid"); 
const watchlistCount = document.getElementById("watchlist-count");
const addMovieForm = document.getElementById("add-movie-form");
const movieTitleInput = document.getElementById("movie-title-input");
const feedbackMessage = document.getElementById("feedback-message");
const checkBtn = document.getElementById("check-btn");
  
// Load movies when the page opens
document.addEventListener("DOMContentLoaded", () => {
  fetchMovies();
  loadSettings();
});

// using the GET /movies
async function fetchMovies() {
    try{
        const data = await fetch("/movies");
        const movies = await data.json();

        if (movies.length === 0) {
          moviesGrid.innerHTML = `<p class="empty-state">Your watchlist is empty. Add a movie above!</p>`; 
          return;
        }

        // making a card for each movie
        moviesGrid.innerHTML = movies.map(movie => { 
          const isAvailable = movie.status === "available";
          const statusClass = isAvailable ? "available" : "pending"; 
          const statusLabel = isAvailable ? "Available Now" : "Pending";
  
          // Render streaming service badges if found
          const servicesHtml = movie.streaming_service &&         
          movie.streaming_service.length > 0 
            ? `<div class="services-list">${movie.streaming_service.map(s => `<span class="service-pill">${s}</span>`).join("")}</div>`
            : `<span class="movie-year">Not streaming on your services 
            yet</span>`; 
  
          return `
            <div class="movie-card"> 
              <div class="card-top">
                <div>
                  <h3 class="movie-title">${movie.title}</h3> 
                  <p class="movie-year">${movie.release_year || "Unknown Year"}</p>
                </div>
                <button class="btn-delete"
                onclick="deleteMovie(${movie.id})" title="Delete 
                movie">&times;</button> 
              </div>
              <div class="card-bottom"> 
                <span class="status-badge
                ${statusClass}">${statusLabel}</span>
                ${servicesHtml} 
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

//use GET /settings 
async function loadSettings() {
    
}