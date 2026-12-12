# Connection Bridge

This folder documents the communication contract between a connected AI agent host and the Intelligent System MCP server.

The current transport remains stdio and the entry point remains the root `server.py`. This folder does not create a second server or an independent transport.

The connected host executes project work and must explicitly report supported events/results. The MCP server cannot independently inspect an IDE, terminal, Problems panel or Debug Console.
