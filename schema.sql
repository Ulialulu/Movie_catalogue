CREATE TABLE IF NOT EXISTS public.movies (
    id SERIAL PRIMARY KEY,
    title VARCHAR(255) NOT NULL CHECK (LENGTH(TRIM(title)) > 0),
    year INTEGER NOT NULL CHECK (year >= 1888),
    genre VARCHAR(100) NOT NULL CHECK (LENGTH(TRIM(genre)) > 0),
    director VARCHAR(255) NOT NULL CHECK (LENGTH(TRIM(director)) > 0),
    status VARCHAR(10) NOT NULL DEFAULT 'planned'
        CHECK (status IN ('watched', 'planned')),
    rating INTEGER CHECK (rating BETWEEN 1 AND 10),
    note TEXT NOT NULL DEFAULT ''
);
