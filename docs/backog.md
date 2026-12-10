# In development

## backend
- [x] initilize django project using the default template
- [x] host at port :8000
- [x] add urls.py
- [x] create base views
- [x] define views logic
- [x] add hash comparison for member and admin (SHA-256 salted)
- [x] add credentials and hash algorithms to .env
- [x] add gateway health check to /health endpoint
- [ ] test endpoints
- [ ] add unit tests (pytest or similar)

## gateway
- [x] initilize js/react project using some gateway/middleware template
- [ ] add main endpoints connected to the backend
- [ ] host at the port :3388
- [ ] test endpoints and backend connectivity
- [ ] add unit tests (Vitest / NTR or similar)

## frontend
- [x] initilize react vite project using the reactjs template
- [x] host at port :3000/
- [ ] create basic frontend pages
- [ ] connect to gateway
- [ ] test design
- [ ] test endpoints and gateway -> backend connectivity
- [ ] add unit tests (Vitest / RTL or similar)

## database
- [x] sanity check the schema at docs/db-schema.md
- [x] create the SQL file for the initial migration schema
- [x] initilize database using the migration
- [ ] test all 3 database on django

## docs
- [x] document base architecture
- [x] document authentication plan
- [x] document initial database schema
- [x] document api contracts
- [x] document frontend routes
- [ ] document dependencies
- [ ] document the type and version of django, react/vite, js
- [ ] document how to initilize & test all applications on README.md

# In waiting

## full-stack
- [ ] manually test backend -> dabase
- [ ] manually test gateway -> backend -> database
- [ ] manually test frontend -> gateway -> backend -> database
- [ ] add full suite of unit tests across all fronts
- [ ] wrap everything in docker, one command deploys all 4 dependencies
- [ ] create a simple CI pipeline for github actions (to run all unit tests)
