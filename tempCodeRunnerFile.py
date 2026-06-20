data = collector.get_data()

df = pd.DataFrame(data)

plt.figure()
plt.bar(df["City"], df["Temperature"])
plt.xticks(rotation=90)
plt.xlabel("City")
plt.ylabel("Temperature (°C)")
plt.title("Temperature in Tunisian Cities")

plt.tight_layout()
plt.show()


norm = plt.Normalize(df['Temperature'].min(), df['Temperature'].max())
colors = plt.cm.coolwarm(norm(df['Temperature']))

plt.figure(figsize=(10, 8))
plt.barh(df['City'], df['Temperature'], color=colors)
plt.xlabel('Temperature (°C)')
plt.title('Temperatures in Tunisian Cities')
plt.tight_layout()
plt.show()