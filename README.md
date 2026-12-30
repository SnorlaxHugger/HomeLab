# Homelab

My 7 year old laptop, now a home server running Ubuntu and Docker. I use it to learn Linux, Docker and databases by messing around and breaking things, and then fixing them.

## What's running

| Folder | What it is |
|---|---|
| `cards-app` | A PostgreSQL database for my card collection, with Adminer to view it in a browser |
| `counter` | My first Docker image. A Python script that remembers how many times it has run. Mainly to just learn how an image would look like |

## How to run it

You need Docker installed!

1. In `cards-app/compose.yaml`, change `the_weird_panda` to your own username, and `100.91.131.64` to `127.0.0.1`.
2. Run this:

```bash
cd cards-app                                      # go into the folder
echo "POSTGRES_PASSWORD=pick-your-own" > .env     # make the password file
sudo docker compose up -d                         # start everything(container in compose.yaml, Cards database and adminer)
```

3. Open `http://127.0.0.1:8081` and log in with system `PostgreSQL`, server `cards`, username `postgres` and your password.

	

## Things I learned

- **Containers get replaced, volumes stay.** I deleted my database container and my cards were still there, because they're saved in a folder outside it.
- **Changing the password in the file does nothing once the database exists.** I restarted everything a bunch of times before I figured out the old password was saved in the volume too.
- **Two devices need to be on the same network to talk.** My PC was on ethernet and the server was on Wi-Fi, so SSH kept timing out. Tailscale fixed it.
- **Passwords go in `.env`, not in `compose.yaml`.** That way I can share my setup without sharing my password.
