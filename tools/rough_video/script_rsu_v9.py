T="""Got RSUs from your company? You could be fined ten lakh, even if you have paid all your tax.|.55
Here is why. If you live in India and own anything abroad, you also have to report it in your tax return, every year. Even if you sold nothing.|.5
Say you have fifteen lakh of company shares, in a foreign account like Fidelity.|.3
Both go in a section called Schedule FA, which means foreign assets. So do u s stocks, and any bank account or property abroad.|.5
Miss it, and the fine can be ten lakh, for each year.|.55
So open your last tax return, and find Schedule FA. Are your shares there?|.4
Then open AIS on the income tax website. It shows the foreign accounts the government already knows about, in case you forgot one.|.5
Missed something? Add up all your shares and accounts abroad.|.3
Under twenty lakh, like our fifteen, there is no ten lakh fine now. But you still have to report it, so correct your return.|.45
Above twenty lakh, use a government scheme called FAST DS. You declare what you missed in past years, and pay one lakh, just once, if the tax was already paid.|.45
The last date is thirty first December. So check today.|.5
Because paying the tax was only half the job.|.9"""
L=[(1,a,a,float(b),"") for a,b in (x.split('|') for x in T.split('\n'))]
