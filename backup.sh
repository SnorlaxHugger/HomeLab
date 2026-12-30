#!/bin/bash
# Saves a copy of my cards database, with today's date in the name
docker exec cards pg_dump -U postgres --inserts postgres > /home/the_weird_panda/backups/cards-$(date +%F).sql
