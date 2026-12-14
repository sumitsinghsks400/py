import  matplotlib.pyplot as plt
from openpyxl.chart import scatter_chart

months = ["jan", "feb", "mar", "apr", "may"]

sales = [10000,3000,7000,8000,9000]

python_sale=[2000,8000,7000,90000,6000]
java_sale=[61000,4000,5000,10000,3000]

#plt.plot(months, sales)
plt.plot(months, sales,marker="o",linestyle="--",color="blue")


plt.title("monthly sale report")
plt.xlabel("month")
plt.ylabel("sale")
plt.show()

#plt.bar(months,sales)
plt.barh(months,sales)
plt.title("bar chart")
plt.xlabel("month")
plt.ylabel("sale")
plt.show()
plt.pie(sales,labels=months,autopct="%1.1f%%")
plt.title("pie")

plt.show()

#scatter_chart
plt.scatter(x=months,y=sales,c="blue")
plt.title("scatter plot")
plt.show()

plt.plot(months,python_sale,marker="o",label="python")
plt.plot(months,java_sale,marker="o",label="java")
plt.title("plot chart")
plt.xlabel("month")
plt.ylabel("sale")
plt.legend()
plt.show()
