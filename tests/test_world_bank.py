from app.services.world_bank import WorldBankClient
client = WorldBankClient()
metadata, data = client.fetch_indicator("NY.GDP.PCAP.CD")
print (metadata["total"])
print(data[:3])