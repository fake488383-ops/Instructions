# Intelligent System Entry Point

Yeh file sirf entry point aur routing ke liye hai. Is mein detailed engineering rules, autonomy policies, permissions, QA procedures, tool/skill management, recovery, learning, testing ya reporting instructions duplicate mat karo.

Jab user kahe `follow agent.md`, `follow agents.md`, `follow AGENTS.md`, `follow agent roadmap`, `follow agile roadmap`, ya is project par koi development task de, to:

1. `Intelligent System/Core Configuration/README.md` ko pehle poora read karo. Yeh Intelligent System ki **single authoritative operating manual** hai.
2. README ke references ke mutabiq `Intelligent System/Core Configuration/intelligent_system.config.json`, canonical MCP server aur relevant Intelligent System modules/resources discover aur load karo.
3. MCP server se live handshake aur required workflow tools invoke karo; sirf configuration ya connection indicator ko proof na samjho.
4. Saari planning, permissions, capability discovery, Skills/Tools/MCP integration, execution, QA, recovery, learning, self-improvement aur reporting decisions Intelligent System ke andar maujood policies ke mutabiq handle karo.
5. Agar kisi detailed rule ki zaroorat ho to usay Intelligent System ke relevant resource mein dhoondo. Root entry file mein nayi detailed policy add ya duplicate na karo.

Agar Intelligent System ya MCP connection unavailable ho to actual blocker report karo; system ko connected ya ready assume mat karo.
