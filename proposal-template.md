# Automation Engineeing: Practicum Proposal

## Student Information
- **Name: Giridhar Bonu**  
- **Date: October 28**  

---

## 1. Project Title
**Popping!**

---

## 2. Overview / Abstract
Lots of the time, I wait for movies to be uploaded to a streaming service to watch them. This is because I don't have enough interest to watch the movie in theaters. However, more often than not, I forget about the movie and/or I don't realize it's been added to Netflix or Amazon already. With this automation, I will be able to keep track of movies I want to watch. Then, I'll automatically send a notification to myself when a streaming service has acquired it. This way, the movie won't slip through the cracks and I can watch it.

---

## 3. Task Description
### 3.1 Manual Process Description

- Steps: Identify a movie to watch –> check when the movie will be added to streaming services –> check which streaming services will host the movie –> check whether or not the streaming service will offer the movie in your region –> watch the movie
- Performer of actions: the person who wants to watch the movie (me)
- Frequency: As many times as the movie is remembered by the performer.

### 3.2 Problem Statement
> What inefficiencies, challenges, or limitations exist in the current process?

The user can forget to keep checking until the streaming service acquires the movie. They could also completely forget about the movie until they chance upon it much later. The user might also think that a service has the movie, but it is actually not available in that region/country.

### 3.3 Automation Goal
> Clearly define what successful automation looks like.
- User will need to define a movie they want to watch only once.
- The user will be automatically notified when a streaming service aquires the movie.
- All the streaming services with the movie will be easily identifiable

---

## 4. Inputs to the Task
> Describe all inputs required for the task.

### 4.1 Input Sources
- Movie title
- API with catalog/streaming-data availability

### 4.2 Input Formats
- Title: plain text
- API: JSON

### 4.3 Input Frequency
- One-time for title
- regular API calls till movie deemed available

---

## 5. Outputs and End States
> Describe the expected results of the automated process.

### 5.1 Outputs
- Notification that the movie has been added 
- Updated UI to reflect change

### 5.2 Output Formats
- Email
- SMS

### 5.3 End State Conditions
> What conditions indicate the task has completed successfully?

---

## 6. Data Transformations
> Describe how data is processed and transformed throughout the task.

### 6.1 Transformation Steps
- Input cleaning: normalize movie title casing
- Parsing / extraction: Query movie search endpoint
- Filtering / validation: Filter API response for user’s region
- Aggregation or computation: available services vs users services
- Formatting: create a notification message based on the information.

### 6.2 Transformation Examples
- "The Odyssey" → Call the API and cross-reference with available services → call the API consistently to keep checking → notify the user when available
- "The Hangover" → Call the API and cross-reference with available services → notify the user it's available
---

## 7. Proposed Automation Approach
> Explain how you plan to automate the task.

### 7.1 Techniques
- API interations
- Scheduled calls
- Relational Database Querying

### 7.2 Tools and Technologies
- Programming languages: Python
- Libraries/frameworks: Pydantic (data validation), SQLAlchemy 
- External services/APIs: The Movie Database (TMDB) API **OR** Watchmode API, Twilio (SMS), SendGrid / Resend (Email)
- Operating system tools: Cron

### 7.3 System Architecture (Optional)
> Describe how components interact (you may include a diagram if desired).

---

## 8. Pseudocode for Automated Task
> Provide high-level pseudocode that outlines the logic of your automation.

```
BEGIN

INITIALIZE API clients (TMDB, Notification Provider)
CONNECT to Database
FETCH movies that are PENDING
QUERY availability of those movies
FIND intersection between user services and available services
IF there is overlap THEN SEND SMS or SEND EMAIL NOTIFICATION
MARK movie as notified
END IF

CLEAN UP connections
END
```

---

## 9. Testing and Validation Plan

- Mismatched cases when typing movies: must resolve to the correct title
- Region Verification: verify that movies unavailable in region are listed as such
- Fallback logic to skip and log unrecognized movie titles or disconnected database queries without halting the batch run.


## 10. References (Optional)
> List any resources, documentation, or tools you plan to use.

---

## Instructor Feedback (To be completed by instructor)
- Approval Status:
- Comments:
- Suggested Improvements:
