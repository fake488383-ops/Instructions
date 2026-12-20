# Tool Manager

Yeh Intelligent Agent ka managed shared tool area hai, alag service ya orchestration brain nahi.

- Engineers pehle installed tools discover karte hain.
- Sirf actual task ki zaroorat par missing Python packages install kiye ja sakte hain.
- MCP ka `install_python_packages` tool packages ko isi directory ke `python-packages/` folder mein install karta hai; global Python environment ko change nahi karta.
- Har installation ka package list, target, exit code aur output MCP response mein milta hai.
- Versions pin karna preferred hai. Untrusted package names, URLs, shell flags aur arbitrary pip arguments reject hote hain.
- Unused tool removal se pehle active task, Engineer consumers aur project references verify karna zaroori hai.
- Tool Manager koi AI agent nahi; decisions Intelligent Engine leta hai, host operation connected AI Agent/MCP capabilities execute karte hain.
