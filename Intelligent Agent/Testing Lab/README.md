# Intelligent Agent Testing Lab

Yeh Testing Lab GitHub Codespaces mein Intelligent Agent framework ki isolated verification ke liye hai. Codespace repository ki cloud copy par chalega; aapke laptop ke original project files ko yeh setup access ya modify nahi karta. Koi test result original project mein apply nahi hota.

## 1. Codespace kholein

1. GitHub par `fake488383-ops/Instructions` repository open karein.
2. `Code` > `Codespaces` > `New with options` select karein.
3. Branch `main` select karein aur available machine type mein 2-core option choose karein.
4. Dev container ke liye default option rehne dein. Is repository ke root mein koi devcontainer config add nahi ki gayi, taake root clean rahe.
5. `Create codespace` par click karein.

## 2. Isolated environment setup karein

Codespace open hone ke baad Terminal mein yeh command run karein:

```bash
bash "Intelligent Agent/Testing Lab/setup.sh"
```

Script:
- Testing Lab ke andar local Python virtual environment banayegi.
- MCP Server ki declared dependencies install karegi.
- Intelligent Brain API ko loopback address `127.0.0.1:8765` par start karegi.
- Brain health endpoint verify karegi.
- Kilo Code ke liye sirf isi Codespace workspace ka `.kilo/kilo.json` MCP config banayegi.
- Runtime database, logs aur virtual environment ko local Git exclude mein rakhegi, taake test artifacts commit na hon.

Agar pehle se Kilo project config maujood ho, script usay overwrite nahi karegi. Aisi surat mein existing config ko manually merge karna hoga.

## 3. Kilo Code connect karein

1. Codespace ke Extensions panel se official Kilo Code extension install karein.
2. Kilo Code open karein aur zaroorat par window reload karein.
3. Kilo Settings > Agent Behaviour > MCP Servers mein `intelligent-agent-testing` ko enabled/connected verify karein.
4. MCP tools list mein `intelligent_brain_status`, `get_readiness_next` aur `get_readiness_status` nazar aane chahiye.
5. Kilo se `intelligent_brain_status` invoke karwa kar Brain health aur readiness handoff ka actual response verify karein.

## 4. Full framework readiness test

Live MCP connection verify hone ke baad Kilo ko yeh exact instruction dein:

```text
Follow AGENTS.md. READINESS_ONLY mode mein complete framework verification chalao. Product files mein koi development change mat karo. Tamam 25 canonical Engineers ko independently activate karo, 25/25 reports collect karo, Engineer-discovered domain checks register aur execute karo, Brain/MCP/tool workflow verify karo, aur dono QA Engineers se independent framework verification karwao. Har PASS ke saath actual commands aur inspectable evidence do. Koi check execute na ho to usay PASS mat kehna. Aakhir mein evidence-based READY, NOT READY, ya BLOCKED report do.
```

## 5. Isolation aur safety rules

- `AGENTS.md` protected hai; isay edit, move, rename ya delete nahi karna.
- Codespace mein repository ki cloud clone use hoti hai. Laptop ka original project folder change nahi hota.
- Testing Lab ke setup se original product project par koi development change nahi hota.
- Test ke dauran generated files Codespace clone mein ho sakti hain; unhein commit ya push na karein.
- Kilo ko READINESS_ONLY ke dauran product implementation ki permission nahi deni.
- Codespace ko stop/delete karne se cloud workspace band hota hai; GitHub par committed source files delete nahi hotin.

## 6. Result ka matlab

- **READY:** Live MCP, Brain, 25/25 Engineer evidence, required domain checks aur independent QA sab actual evidence ke saath PASS.
- **NOT READY:** Framework ka koi required check fail hua.
- **BLOCKED:** Koi external permission, Kilo connection, runtime dependency ya host capability available nahi thi.

Codespace ka successfully open hona ya Brain health PASS hona akela framework READY hone ka proof nahi hai.

## References

- [GitHub Codespaces: create a Codespace](https://docs.github.com/en/codespaces/developing-in-a-codespace/creating-a-codespace-for-a-repository)
- [Kilo Code: MCP configuration](https://kilo.ai/docs/automate/mcp/using-in-kilo-code)
