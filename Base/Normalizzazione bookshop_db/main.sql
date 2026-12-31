DROP TABLE IF EXISTS book CASCADE;
DROP TABLE IF EXISTS customer CASCADE;
DROP TABLE IF EXISTS author CASCADE;
DROP TABLE IF EXISTS genre CASCADE;
DROP TABLE IF EXISTS staff CASCADE;
DROP TABLE IF EXISTS sale CASCADE;
DROP TABLE IF EXISTS book_author CASCADE;
DROP TABLE IF EXISTS book_genre CASCADE;

CREATE TABLE book (
	book_isbn CHAR(17) PRIMARY KEY,
	book_title VARCHAR(50) NOT NULL,
	book_price REAL NOT NULL
);

CREATE TABLE customer (
    customer_id INTEGER PRIMARY KEY,
    customer_name VARCHAR(50) NOT NULL,
    customer_email VARCHAR(50) UNIQUE NOT NULL,
    customer_city VARCHAR(50)
);

CREATE TABLE author (
    author_id INTEGER PRIMARY KEY,
    author_name VARCHAR(50) NOT NULL,
    author_nationality VARCHAR(50)
);

CREATE TABLE genre (
    genre_id INTEGER PRIMARY KEY,
    genre_name VARCHAR(50) NOT NULL
);

CREATE TABLE staff (
    staff_id INTEGER PRIMARY KEY,
    staff_name VARCHAR(50) NOT NULL,
    staff_role VARCHAR(50) NOT NULL
);

CREATE TABLE sale (
	sale_id INTEGER PRIMARY KEY,
	sale_date DATE NOT NULL,
	quantity INTEGER NOT NULL,
	customer_id INTEGER REFERENCES customer(customer_id),
    book_isbn CHAR(17) REFERENCES book(book_isbn),
    staff_id INTEGER REFERENCES staff(staff_id)
);

CREATE TABLE book_author (
    book_isbn CHAR(17) REFERENCES book(book_isbn),
    author_id INTEGER REFERENCES author(author_id),

    PRIMARY KEY (book_isbn, author_id)
);

CREATE TABLE book_genre (
    book_isbn CHAR(17) REFERENCES book(book_isbn),
    genre_id INTEGER REFERENCES genre(genre_id),

    PRIMARY KEY (book_isbn, genre_id)
);


\copy book FROM 'C:\Users\Leonardo\Desktop\Progetti\Normalizzazione bookshop_db\tabelle csv\book.csv' WITH (FORMAT CSV, HEADER TRUE)
\copy customer FROM 'C:\Users\Leonardo\Desktop\Progetti\Normalizzazione bookshop_db\tabelle csv\customer.csv' WITH (FORMAT CSV, HEADER TRUE)
\copy author FROM 'C:\Users\Leonardo\Desktop\Progetti\Normalizzazione bookshop_db\tabelle csv\author.csv' WITH (FORMAT CSV, HEADER TRUE)
\copy genre FROM 'C:\Users\Leonardo\Desktop\Progetti\Normalizzazione bookshop_db\tabelle csv\genre.csv' WITH (FORMAT CSV, HEADER TRUE)
\copy staff FROM 'C:\Users\Leonardo\Desktop\Progetti\Normalizzazione bookshop_db\tabelle csv\staff.csv' WITH (FORMAT CSV, HEADER TRUE)
\copy sale FROM 'C:\Users\Leonardo\Desktop\Progetti\Normalizzazione bookshop_db\tabelle csv\sale.csv' WITH (FORMAT CSV, HEADER TRUE)
\copy book_author FROM 'C:\Users\Leonardo\Desktop\Progetti\Normalizzazione bookshop_db\tabelle csv\book_author.csv' WITH (FORMAT CSV, HEADER TRUE)
\copy book_genre FROM 'C:\Users\Leonardo\Desktop\Progetti\Normalizzazione bookshop_db\tabelle csv\book_genre.csv' WITH (FORMAT CSV, HEADER TRUE)
