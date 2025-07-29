# Ref Tools MCP Server Dockerfile
FROM node:18-alpine

WORKDIR /app

# Install git and other tools needed for ref-tools
RUN apk add --no-cache git python3 make g++

# Install ref-tools globally
RUN npm install -g ref-tools-mcp@latest

# Create a simple MCP server wrapper
COPY server.js .
COPY package.json .

RUN npm install

EXPOSE 8080

CMD ["node", "server.js"]