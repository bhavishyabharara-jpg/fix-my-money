T="""Got RSUs from your company? You could be fined ten lakh, even if you have paid all your tax.|.55
Here is why. If you live in India, you also have to report everything you own abroad in your tax return, every year. Even if you sold nothing.|.45
You report it in a section called Schedule FA, short for foreign assets.|.4
Four things go in it. Your foreign shares, like vested RSUs and u s stocks. The broker account that holds them. Your foreign bank accounts. And any property abroad.|.4
For each one, you fill in what it was worth, and what you earned from it.|.5
So open your last tax return, and find Schedule FA. Are all of these there?|.4
Not sure what you have? Open AIS on the income tax website. It shows the foreign accounts the government already knows about.|.5
Something missing? If your shares and accounts add up to twenty lakh or less, there is no ten lakh fine now. Just correct your return.|.45
If it is more, fix your past years with a government scheme called FAST DS. You file one form on the same website, and pay one lakh, just once, if the tax was already paid.|.45
It closes on thirty first December. So check today.|.5
Because paying the tax was only half the job.|.9"""
L=[(1,a,a,float(b),"") for a,b in (x.split('|') for x in T.split('\n'))]
