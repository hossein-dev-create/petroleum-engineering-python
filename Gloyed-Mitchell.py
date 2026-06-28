import numpy as np
import matplotlib.pyplot as plt
from matplotlib import style
  


month = np.arange(1,42,1)

n_wells = np.array([2,1,3,4,4,6,12,16,21,28,48,55,
                    59,65,74,79,87,91,93,96,93,93,
                    95,94,95,92,94,94,93,95,91,93,
                    92,88,87,90,88,88,87,82,85])

avg_daily_oil = np.array([400,500,700,1300,1200,1900,
                          3600,4900,6100,7500,9800,11700,
                          9900,10000,10200,11400,10800,9200,
                          9000,8300,7200,6400,5800,5400,5000,
                          4400,4200,4000,3400,3200,3100,2900,
                          3000,2900,2000,2400,2100,2200,2100,
                          2000,2100])   # bbl

avg_daily_gor = np.array([625,750,875,1000,950,1000,1200,1200,
                          1400,1700,1800,1900,2100,2400,2750,
                          3200,4100,4800,5300,5900,6800,7500,
                          7600,7700,7800,7500,7300,7300,6800,
                          6300,6100,5700,5300,5100,4900,4800,
                          4500,4500,4300,4000,3600])    # scf/STB

avg_pres = np.array([2700,2700,2700,2490,2490,2490,2280,
                     2280,2280,2070,2070,2070,1860,1860,
                     1860,1650,1650,1650,1250,1115,1000,
                     900,825,740,725,565,530,500,450,405,
                     350,310,390,300,280,310,300,325,300,
                     275,225]) # psig

daily_oil_per_well = np.round(avg_daily_oil/n_wells,2)      # bbl
monthly_oil = np.round(30.4*avg_daily_oil,2)                # bbl/Month
cum_oil = np.round(monthly_oil.cumsum()/1e6,2)              # MMSTB
monthly_gas = np.round(monthly_oil*avg_daily_gor/1e4,2)     # x10000 SCF/Month
cum_gas = np.round(monthly_gas.cumsum(),2)                  # MMMSCF
cum_gor = np.round(cum_gas/cum_oil,2)                       # MMSCF/STB



style.use('style.mplstyle')

# plt.figure()
# plt.plot()

fig = plt.figure()
ax1 = fig.add_subplot()
ax1.plot(cum_oil,avg_daily_oil,'b-',label='Avg. Daily oil (bbl)')
ax1.plot(cum_oil,avg_daily_gor,'r-',label='Avg. Daily GOR (SCF/STB)')
ax1.set_xlabel('Cumulative Production, MMSTB')
ax1.set_ylabel("Daily Oil, bbl      Daily GOR, SCF/STB")
ax1.set_xlim(0,7)
ax1.set_ylim(0,14000)

ax2 = ax1.twinx()
ax2.plot(cum_oil,avg_pres,'c:',label='Reservoir Pressure, psig')
ax2.set_ylim(0,2800)
ax2.set_ylabel('Reservoir Pressure, psig')

ax3 = ax1.twinx()
ax3.spines['right'].set_position(('axes',1.2))
ax3.plot(cum_oil,cum_gor,'g--',label='Cumulative GOR (SCF/STB)')
ax3.set_ylim(0,700000)
ax3.set_ylabel('Cumulative GOR, (SCF/STB)')

fig.legend(bbox_to_anchor=(0.7,0))
ax1.grid(True)

ax1.annotate('Rising daily oil due\nto development',(0.5,5500),(1,6000),arrowprops=dict(arrowstyle='->'))
ax1.annotate('Cut back in\nproduction',(2,11100),(3,12000),arrowprops=dict(arrowstyle='->',connectionstyle='arc3 , rad=0.3'))

ax1.scatter(2.1,10000,fc='none',ec='r',s=2000)
plt.show()
