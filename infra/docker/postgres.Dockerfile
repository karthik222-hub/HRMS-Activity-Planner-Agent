FROM postgres:15

COPY infra/db/schemas.sql /docker-entrypoint-initdb.d/

ENV POSTGRES_DB=activity_planner
ENV POSTGRES_USER=user
ENV POSTGRES_PASSWORD=password