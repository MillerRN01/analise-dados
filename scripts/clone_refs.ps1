New-Item -ItemType Directory -Path .\referencias -Force | Out-Null
if (-not (Test-Path .\referencias\mcp-pandas)) { git clone https://github.com/devantage/mcp-pandas.git .\referencias\mcp-pandas }
if (-not (Test-Path .\referencias\eda-agent-mcp)) { git clone https://github.com/ivinanil/eda-agent-mcp.git .\referencias\eda-agent-mcp }
if (-not (Test-Path .\referencias\data-analysis-mcp)) { git clone https://github.com/boyzhang666/data-analysis-mcp.git .\referencias\data-analysis-mcp }
if (-not (Test-Path .\referencias\enterprise-data-analysis-skill)) { git clone https://github.com/nothingbody/enterprise-data-analysis-skill.git .\referencias\enterprise-data-analysis-skill }
