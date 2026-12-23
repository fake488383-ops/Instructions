# Testing Machine

Is folder mein Docker-based isolated Linux environment ki configuration hai.

## Start

Is directory mein terminal khol kar chalayein:

```bash
docker compose up -d --build
```

## Check

```bash
docker compose ps
docker compose exec testing-machine python --version
```

## Stop

```bash
docker compose down
```

Machine abhi sirf sandbox environment provide karti hai. Intelligent Agent ki test copy, MCP connection, automated test runner aur readiness gates aglay implementation steps mein add honge. Container ko host filesystem ka unrestricted access ya Docker socket nahi diya gaya.
