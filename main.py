import os

# Cron confession: five asterisks, zero patience.
TEXT = "Sorry, I read '* * * * *' as monthly, with enthusiasm; those five asterisks looked like they were applauding."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
print(TEXT)
