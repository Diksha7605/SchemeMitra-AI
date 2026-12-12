BEGIN TRANSACTION;
CREATE TABLE IF NOT EXISTS "schemes" (
	"id"	INTEGER,
	"name"	TEXT NOT NULL,
	"category"	TEXT NOT NULL,
	"description"	TEXT NOT NULL,
	"about"	TEXT,
	"benefits"	TEXT,
	"eligibility"	TEXT,
	"documents"	TEXT,
	"application_process"	TEXT,
	"official_url"	TEXT,
	PRIMARY KEY("id" AUTOINCREMENT)
);
COMMIT;
