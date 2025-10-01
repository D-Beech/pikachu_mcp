# Minimal MCP Server

A minimal Model Context Protocol (MCP) server built with Python.

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the server:
   ```bash
   python server.py
   ```

## What it does

- Provides a simple `echo` tool that returns whatever text you send it
- Uses the `fastmcp` library for minimal setup
- Communicates via stdio (standard input/output) by default
