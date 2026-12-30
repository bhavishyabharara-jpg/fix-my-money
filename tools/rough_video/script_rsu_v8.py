T="""Got RSUs from your company? You could be fined ten lakh, even if you have paid all your tax.|.55
Because you also have to tell the government that you own them.|.45
Say you have fifteen lakh of company shares, in a foreign account like Fidelity.|.35
Your tax return has a section called Schedule FA. It means foreign assets. The shares go there, and so does the account. Every year, even if you sold nothing.|.55
So open your last tax return, and find Schedule FA. If your shares are not there, you missed it.|.5
Not sure what you have abroad? On the income tax website, open your AIS. It shows the foreign accounts that the government already knows about.|.55
Missed something? Add up all your shares and bank accounts abroad.|.35
If the total is under twenty lakh, there is no ten lakh fine now. Just correct your return, and add them.|.5
If it is above twenty lakh, use a government scheme called FAST DS. You declare what you missed in past years, and pay one lakh, just once, if the tax was already paid.|.5
The last date is thirty first December. So check today.|.5
Because paying the tax was only half the job.|.9"""
L=[(1,a,a,float(b),"") for a,b in (x.split('|') for x in T.split('\n'))]
