INSERT INTO Portal.Employer (companyName, email, rating, strikeCount, employerStatus) VALUES
  ('Acme Corp', 'hr@acme.com', 4.5, 0, 'active'),
  ('Globex', 'jobs@globex.com', 3.2, 0, 'active');

INSERT INTO Portal.JobPosting (title, description, location, salary, jobPostingStatus, employerId) VALUES
  ('Backend Python', 'Build APIs', 'Remote', 2500, 'open', 1),
  ('Frontend React', 'SPA dev', 'Berlin', 2300, 'open', 2);

INSERT INTO Portal.[User] (firstName, lastName, email, applicationsCount) VALUES
  ('Dasha', 'Shamraeva', 'dasha@example.com', 0),
  ('Ivan', 'Ivanov', 'ivan@example.com', 0);

INSERT INTO Portal.Application (userId, employerId, jobPostingId, rating) VALUES
  (1, 1, 1, NULL),
  (2, 2, 2, NULL);
