import matplotlib.pyplot as plt 
temperature = [
    14.8,  # Dec 19, 2026
    14.6,  # Dec 20, 2026
    16.2,  # Dec 21, 2026
    15.2,  # Dec 22, 2026 (16.2 - 1)
    14.2,  # Dec 23, 2026 (15.2 - 1)
    13.2,  # Dec 24, 2026 (14.2 - 1)
    12.2,  # Dec 25, 2026 (13.2 - 1)
    15.6,  # Dec 26, 2026
    13.6,  # Dec 27, 2026
    10.3,  # Dec 28, 2026 (alternate reports list 12.9)
    12.4,  # Dec 29, 2026
    16.6,  # Dec 30, 2026
    15.7,  # Dec 31, 2026
    15.4,  # Jan 1, 2027
    14.4   # Jan 2, 2027 (15.4 - 1)
]
days = list(range(1,16))
plt.plot(days,temperature,marker='o')
plt.title('Bhavnagar Recent 15 days temperature data')
plt.xlabel("Days")
plt.ylabel("Temperature")
plt.grid()
plt.xticks(days)
plt.axhline(12)
plt.axvline(8,linestyle='--',color='red')
plt.annotate(
    'Minimum Temperature in season (10.3°C)',
    xy=(10, 10.3),
    xytext=(11.2, 10.6),
    arrowprops=dict(arrowstyle='->', color='black')
)
plt.tight_layout()
plt.show()