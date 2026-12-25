USE raw_job_description;

--USE NOT EXISTS because we won't modify this table much
-- Because I'll go for ELT architecture so this is the raw data table, splitting into multiple tables will be done in the Transform stage, so this table will be used for raw data storage only
CREATE TABLE NOT EXISTS LINKEDIN(
    id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY, -- UNSIGNED start with positive numbers
    company_name TEXT,
    job_title TEXT,
    job_description TEXT, --TEXT data type is used for long text
    job_type VARCHAR(50),
    job_location VARCHAR(255),
    date_posted DATE,
    skills_required TEXT,
    job_URL TEXT,
    source_platform TEXT,
    about_the_company TEXT,

) 
CREATE TABLE NOT EXISTS SEEK(
    id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY, -- UNSIGNED start with positive numbers
    company_name TEXT,
    job_title TEXT,
    job_description TEXT, --TEXT data type is used for long text
    job_type VARCHAR(50),
    job_location VARCHAR(255),
    date_posted DATE,
    skills_required TEXT,
    job_URL TEXT,
    source_platform TEXT,
    about_the_company TEXT,

) 
CREATE TABLE NOT EXISTS (
    id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY, -- UNSIGNED start with positive numbers
    company_name TEXT,
    job_title TEXT,
    job_description TEXT, --TEXT data type is used for long text
    job_type VARCHAR(50),
    job_location VARCHAR(255),
    date_posted DATE,
    skills_required TEXT,
    job_URL TEXT,
    source_platform TEXT,
    about_the_company TEXT,

) 





-------- Create the database if it does not already exist
CREATE DATABASE IF NOT EXISTS raw_job_description;

USE raw_job_description;

-- Raw/Bronze table: preserve job information from different sources
CREATE TABLE IF NOT EXISTS job_description_raw (

    -- Internal unique record identifier
    id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,

    -- Source identification
    source_platform VARCHAR(50) NOT NULL,
    source_job_id VARCHAR(255),

    -- Job information
    company_name VARCHAR(255),
    job_title VARCHAR(255),
    job_description MEDIUMTEXT,
    job_type VARCHAR(100),
    job_location VARCHAR(255),

    -- Posting date
    posted_date_text VARCHAR(100),
    date_posted DATE,

    -- Additional job information
    skills_required_raw TEXT,
    job_url VARCHAR(2048),
    about_the_company MEDIUMTEXT,

    -- Data collection metadata
    extracted_at DATETIME(3) NOT NULL
        DEFAULT CURRENT_TIMESTAMP(3),

    -- Preserve the original structured source response
    raw_payload JSON,

    -- Useful indexes for searching source records
    INDEX idx_source_job (source_platform, source_job_id),
    INDEX idx_date_posted (date_posted)

) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
