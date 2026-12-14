CREATE TABLE Countries (
    CountryID SERIAL PRIMARY KEY,
    Country VARCHAR(100),
    NOC CHAR(3)
);

CREATE TABLE Sports (
    SportID SERIAL PRIMARY KEY,
    Sport VARCHAR(100)
);

CREATE TABLE Events (
    EventID SERIAL PRIMARY KEY,
    Event VARCHAR(255),
    SportID INT,
    FOREIGN KEY (SportID) REFERENCES Sports(SportID)
);

CREATE TABLE Athletes (
    AthleteID SERIAL PRIMARY KEY,
    Name VARCHAR(255),
    Sex CHAR(1),
    Age INT,
    Height INT,
    Weight NUMERIC,
    CountryID INT,
    FOREIGN KEY (CountryID) REFERENCES Countries(CountryID)
);

CREATE TABLE Participation (
    ParticipationID SERIAL PRIMARY KEY,
    AthleteID INT,
    EventID INT,
    Year INT,
    Medal VARCHAR(20),
    FOREIGN KEY (AthleteID) REFERENCES Athletes(AthleteID),
    FOREIGN KEY (EventID) REFERENCES Events(EventID)
);

ALTER TABLE athletes
ALTER COLUMN height TYPE NUMERIC
USING height::NUMERIC;

ALTER TABLE athletes
ALTER COLUMN weight TYPE NUMERIC
USING weight::NUMERIC;

SELECT COUNT(*) FROM sports;

SELECT * FROM sports
ORDER BY sportid
LIMIT 10;

SELECT COUNT(*) FROM events;

SELECT * FROM events
ORDER BY eventid
LIMIT 10;

SELECT COUNT(*) FROM countries;
SELECT COUNT(*) FROM sports;
SELECT COUNT(*) FROM events;
SELECT COUNT(*) FROM athletes;
SELECT COUNT(*) FROM participation;

	SELECT
    p.participationid,
    a.name,
    a.sex,
    c.country,
    s.sport,
    e.event,
    p.year,
    p.medal
FROM participation p
JOIN athletes a
    ON p.athleteid = a.athleteid
JOIN countries c
    ON a.countryid = c.countryid
JOIN events e
    ON p.eventid = e.eventid
JOIN sports s
    ON e.sportid = s.sportid
LIMIT 20;


-- =========================================
-- ANALYSIS 1: Top 10 Countries by Medals
-- =========================================

SELECT
    c.country,
    COUNT(*) AS total_medals
FROM participation p
JOIN athletes a
    ON p.athleteid = a.athleteid
JOIN countries c
    ON a.countryid = c.countryid
WHERE p.medal IS NOT NULL
GROUP BY c.country
ORDER BY total_medals DESC
LIMIT 10;


-- =========================================
-- ANALYSIS 2: Top 10 Sports by Medals
-- =========================================

SELECT
    s.sport,
    COUNT(*) AS total_medals
FROM participation p
JOIN events e
    ON p.eventid = e.eventid
JOIN sports s
    ON e.sportid = s.sportid
WHERE p.medal IS NOT NULL
GROUP BY s.sport
ORDER BY total_medals DESC
LIMIT 10;


-- =========================================
-- ANALYSIS 3: Participation by Gender
-- =========================================

SELECT
    a.sex,
    COUNT(*) AS total_participations
FROM participation p
JOIN athletes a
    ON p.athleteid = a.athleteid
GROUP BY a.sex
ORDER BY total_participations DESC;

-- =========================================
-- ANALYSIS 4: Participation Over Time
-- =========================================

SELECT
    p.year,
    COUNT(*) AS total_participations
FROM participation p
GROUP BY p.year
ORDER BY p.year;

-- =========================================
-- ANALYSIS 5: Medal Distribution
-- =========================================

SELECT
    p.medal,
    COUNT(*) AS total_medals
FROM participation p
WHERE p.medal IS NOT NULL
GROUP BY p.medal
ORDER BY total_medals DESC;