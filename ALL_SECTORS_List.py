# -*- coding: utf-8 -*-
"""
Created on Wed Sep 23 22:22:57 2026

Updated 2026-10-03: baskets re-built from the TJI screenshots + new sectors appended at the end.

@author: HP
"""


weights_polymers = {
    "DCMSHRIRAM.NS": 2.98,
    "DCW.NS": 0.43,
    "DHUNINV.NS": 0.21,
    "FINPIPE.NS": 2.01,           # Finolex Industries
    "GAIL.NS": 2.23,
    "HINDPETRO.NS": 1.4,
    "IOC.NS": 3.37,
    "JBFIND.NS": 0.01,
    "MRPL.NS": 0.43,
    "ONGC.NS": 5.68,
    "OIL.NS": 1.14,
    "POLYLINK.NS": 0.01,          # verify
    "RELIANCE.NS": 77.13,
    "STYRENIX.NS": 0.85,
    "SPLPETRO.NS": 2.11,          # Supreme Petrochem
}

weights_pipes = {
    "ASTRAL.NS": 40.39,
    "FINPIPE.NS": 14.04,
    "JNSOLAR.NS": 1.51,
    "PRAKASH.NS": 0.45,
    "PRAKASHPIP.NS": 1.53,
    "PPFAS.NS": 4.52,
    "SKIPPER.NS": 0.77,
    "SUPREMEIND.NS": 36.80
}
weights_it_large_cap = {
    "HCLTECH.NS": 14.66,
    "INFOE.NS": 3.10,               # Info Edge
    "INFY.NS": 22.37,
    "TCS.NS": 45.31,
    "TECHM.NS": 4.82,               # Tech Mahindra
    "WIPRO.NS": 9.70,
}

weights_it_small_cap = {
    "63MOONS.NS": 1.83,
    "ACCELYA.NS": 0.93,
    "AURUM.NS": 0.58,             # Aurum Proptech - verify
    "AXISCADES.NS": 1.87,
    "BSOFT.NS": 5.26,             # Birlasoft
    "CIGNITI.NS": 1.87,
    "CYIENT.NS": 6.69,
    "DATAMATICS.NS": 1.82,
    "EXPLEOSOL.NS": 0.62,         # Expleo Solutions - verify
    "FSL.NS": 11.52,              # Firstsource
    "HCLINFOSYS.NS": 0.2,         # HCL Infosystems - verify
    "HAPPSTMNDS.NS": 4.4,
    "HGS.NS": 1.07,
    "INFINITE.NS": 0.77,
    "INTELLECT.NS": 4.62,
    "JUSTDIAL.NS": 3.37,
    "KPITTECH.NS": 16.99,
    "MASTEK.NS": 3.2,
    "MATRIMONY.NS": 0.56,
    "NIITLTD.NS": 0.82,           # NIIT
    "NEWGEN.NS": 6.86,
    "NUCLEUS.NS": 1.04,           # Nucleus Software Exports
    "ONMOBILE.NS": 0.24,
    "PRIMEFOCUS.NS": 1.36,
    "QUICKHEAL.NS": 0.78,
    "RAMCOSYS.NS": 0.6,
    "SAKSOFT.NS": 0.99,
    "SASKEN.NS": 1.15,
    "SONATSOFTW.NS": 4.76,
    "TAKE.NS": 0.05,              # Take Solutions - verify
    "VAKRANGEE.NS": 0.52,
    "ZENTEC.NS": 6.31,
    "ECLERX.NS": 6.34,
}

weights_pipe_manufactures = {
    "APLAPOLLO.NS": 20.57,
    "ASTRAL.NS": 12.62,
    "ELECTCAST.NS": 3.0,
    "FINPIPE.NS": 4.39,
    "GANDHITUBE.NS": 0.36,
    "JISLJALEQS.NS": 0.47,        # Jain Irrigation Systems
    "JINDALSAW.NS": 7.16,
    "MAHSEAMLES.NS": 4.6,
    "MANINDS.NS": 0.86,
    "PRAKASH.NS": 0.14,
    "RATNAMANI.NS": 8.94,
    "SKIPPER.NS": 0.24,
    "SRIPIPES.NS": 0.36,          # Srikalahasthi Pipes - verify
    "SUPREMEIND.NS": 11.5,
    "SURYAROSNI.NS": 1.95,
    "TATAMETALI.NS": 0.71,        # Tata Metaliks (screenshot: Tata Metal-Amalgamat) - verify
    "TIINDIA.NS": 11.36,
    "WELCORP.NS": 10.78,
}

weights_qsr = {
    "BARBEQUE.NS": 1.28,          # Barbeque-Nation
    "COFFEEDAY.NS": 0.33,
    "DEVYANI.NS": 20.6,
    "JUBLFOOD.NS": 49.62,
    "RBA.NS": 4.26,
    "SAPPHIRE.NS": 10.76,
    "SPECIALITY.NS": 0.75,        # verify
    "WESTLIFE.NS": 12.41,
}

weights_packaging = {             # TJI Packaging and Containers
    "BALMLAWRIE.NS": 7.54,
    "BILCARE.NS": 0.98,           # verify
    "EPL.NS": 30.18,
    "EMMBI.NS": 0.76,
    "EKC.NS": 6.48,               # Everest Kanto Cylinder
    "FLEXITUFF.NS": 0.21,
    "HITECHCORP.NS": 1.49,        # Hitech Corporation
    "HUHTAMAKI.NS": 6.68,
    "KAIRACAN.NS": 0.72,          # verify
    "KANPRPLA.NS": 1.16,          # Kanpur Plastipack - verify
    "MOLDTKPAC.NS": 7.0,          # Mold-tek Packaging
    "ORICONENT.NS": 1.45,         # Oricon Enterprises
    "TCPLPACK.NS": 18.37,
    "TPLPLASTEH.NS": 2.84,
    "TECHNOCRAFT.NS": 14.13,      # verify (Technocraft Industries - TIIL)
}

weights_logistics = {
    "ADANIPORTS.NS": 55.12,
    "AEGISLOG.NS": 5.96,
    "GATI.NS": 0.19,              # Allcargo Gati - verify
    "ALLCARGO.NS": 0.66,
    "BLUEDART.NS": 3.2,
    "CONCOR.NS": 9.26,
    "ESSARSHPNG.NS": 0.1,         # Essar Shipping - verify
    "GESHIP.NS": 2.86,
    "GPPL.NS": 1.47,
    "JSWINFRA.NS": 14.44,
    "MAHLOG.NS": 0.42,
    "MERCATOR.NS": 0.01,
    "NAVKARCORP.NS": 0.33,
    "SEAMEC.NS": 0.54,
    "SCI.NS": 1.72,
    "SICALLOG.NS": 0.12,
    "SNOWMAN.NS": 0.17,
    "TCIEXP.NS": 0.53,
    "TCI.NS": 1.87,               # Transport Corporation of India
    "TRANSWORLD.NS": 0.12,        # Transworld Shipping - verify
    "VRLLOG.NS": 0.91,
}

weights_agro_chem = {
    "AARTIIND.NS": 2.72,
    "BASF.NS": 2.21,
    "GODREJAGRO.NS": 2.21,
    "HERANBA.NS": 0.68,
    "IPL.NS": 1.24,               # India Pesticides
    "INSECTICID.NS": 1.39,
    "MOL.NS": 0.4,                # Meghmani Organics - verify
    "PIIND.NS": 40.15,
    "PUNJABCHEM.NS": 0.53,
    "RALLIS.NS": 2.78,
    "SHARDACROP.NS": 3.65,
    "TATACHEM.NS": 2.95,
    "UPL.NS": 39.08,
}

weights_nbfc_non_deposit = {
    "ABCAPITAL.NS": 6.66,
    "APTUS.NS": 2.08,
    "CHOLAFIN.NS": 17.15,
    "EDELWEISS.NS": 0.39,
    "HOMEFIRST.NS": 1.24,
    "IFCI.NS": 1.66,
    "LTF.NS": 5.23,
    "MASFIN.NS": 0.65,
    "MANAPPURAM.NS": 2.73,
    "MOTILALOFS.NS": 5.01,
    "MUTHOOTFIN.NS": 13.03,
    "PTC.NS": 0.68,
    "POONAWALLA.NS": 3.77,
    "PFC.NS": 18.56,
    "RECLTD.NS": 15.25,
    "SREINFRA.NS": 0.01,          # delisted - verify
    "SAMMAANCAP.NS": 1.29,
    "TATAINVEST.NS": 4.38,
    "TFCILTD.NS": 0.22,           # Tourism Finance Corp
}

weights_solar = {                 # TJI Solar Panel Mfg
    "ALPEXSOLAR.NS": 1.17,        # verify
    "APSL.NS": 0.61,              # Australian Premium Solar - verify
    "INA.NS": 4.57,               # Insolation Energy - verify
    "PREMIERENE.NS": 32.95,
    "REFEX.NS": 0.22,
    "SOLEX.NS": 0.58,
    "SWELECTES.NS": 0.65,
    "WAAREEENER.NS": 54.99,
    "WEBELSOLAR.NS": 4.26,
}

weights_pharma_smallcap = {       # screenshot cut off (~28% missing, ~8 names between Hester and Morepen)
    "AARTIDRUGS.NS": 1.24,
    "ALBERTDAVD.NS": 0.19,
    "AMRUTANJAN.NS": 0.74,
    "ANUHPHRMA.NS": 0.3,          # verify
    "ASTRAZEN.NS": 8.4,           # AstraZeneca Pharma India
    "BAJAJHCARE.NS": 0.84,
    "BALPHARMA.NS": 0.06,
    "BPL.NS": 0.27,               # Bharat Parenterals - verify
    "CAPLIPOINT.NS": 5.96,
    "CLARIS.NS": 0.86,            # delisted - verify
    "CORALAB.NS": 0.1,            # verify
    "DCAL.NS": 1.36,              # Dishman Carbogen Amcis
    "ERIS.NS": 7.5,
    "EVERESTO.NS": 0.1,           # Everest Organics - verify
    "FDC.NS": 2.59,
    "FREDUN.NS": 0.13,            # verify
    "GRANULES.NS": 4.64,
    "GUFICBIO.NS": 1.34,
    "HESTERBIO.NS": 0.5,
    "MOREPENLAB.NS": 1.07,
    "NGLFINE.NS": 0.28,
    "NECLIFE.NS": 0.21,           # Nectar Lifesciences
    "NEULANDLAB.NS": 5.83,
    "NOVARTIND.NS": 0.79,         # delisted - verify
    "NURECA.NS": 0.09,
    "PANACEABIO.NS": 1.09,
    "PREVEST.NS": 0.22,           # Prevest Denpro - verify
    "RPGLIFE.NS": 1.48,
    "SMSLIFE.NS": 0.14,           # SMS Lifesciences - verify
    "SMSPHARMA.NS": 0.77,
    "SEQUENT.NS": 1.35,
    "SHILPAMED.NS": 2.54,
    "STAR.NS": 2.43,              # Strides Pharma Science
    "SPARC.NS": 1.88,
    "SUVEN.NS": 1.1,
    "TTKHLTCARE.NS": 0.66,
    "THEMISMED.NS": 0.54,
    "UNICHEMLAB.NS": 1.94,
    "VIVIMEDLAB.NS": 0.02,        # verify
    "WINDLAS.NS": 0.84,
    "WINTAC.NS": 0.14,            # verify
    "WOCKPHARMA.NS": 9.31,
    "ZENOTECH.NS": 0.13,          # verify
}

weights_hospitals = {
    "AASHKA.BO": 0.06,            # Aashka Hospitals - verify
    "APOLLOHOSP.NS": 14.1,
    "ARTEMISMED.NS": 1.01,
    "ASTERDM.NS": 6.45,
    "DRAGARWAL.NS": 0.53,         # Dr Agarwal's Eye Hospital - verify
    "FORTIS.NS": 11.32,
    "GPTHEALTH.NS": 0.33,
    "MEDANTA.NS": 8.89,           # Global Health
    "HCG.NS": 1.99,               # HealthCare Global Enterprises
    "INDRAMEDCO.NS": 0.97,
    "JLHL.NS": 2.75,              # Jupiter Life Line Hospitals
    "KOVAI.NS": 1.53,             # Kovai Medical Center - verify
    "KIMS.NS": 6.64,
    "MAITREYA.NS": 0.06,          # Maitreya Medicare - verify
    "MAXHEALTH.NS": 28.33,
    "NH.NS": 9.21,
    "RAINBOW.NS": 3.74,
    "SHALBY.NS": 0.99,
    "YATHARTH.NS": 1.11,
}

weights_diagnostics = {           # TJI Diagnostic Chains
    "APOLLOHOSP.NS": 7.9,
    "LALPATHLAB.NS": 33.28,
    "FORTIS.NS": 16.34,
    "KRSNAA.NS": 4.25,
    "METROPOLIS.NS": 13.07,
    "SURAKSHA.NS": 2.3,
    "THYROCARE.NS": 6.32,
    "VIJAYA.NS": 16.55,
}

weights_cement = {
    "ACC.NS": 4.15,
    "ABREL.NS": 1.34,             # Aditya Birla Real Estate (ex-Century Textiles)
    "AMBUJACEM.NS": 14.77,
    "BIRLACORPN.NS": 0.91,
    "DALBHARAT.NS": 2.85,
    "DALMIASUG.NS": 0.34,
    "DECCANCE.NS": 0.13,
    "GRASIM.NS": 11.5,
    "HEIDELBERG.NS": 0.51,
    "INDIACEM.NS": 0.99,
    "JKCEMENT.NS": 4.32,
    "JKLAKSHMI.NS": 1.06,
    "KCP.NS": 0.18,
    "KESORAMIND.NS": 0.01,
    "MANGLMCEM.NS": 0.24,
    "NCLIND.NS": 0.08,
    "NUVOCO.NS": 1.27,
    "ORIENTCEM.NS": 0.79,
    "PRSMJOHNSN.NS": 0.34,
    "RAIN.NS": 0.04,
    "SAGCEM.NS": 0.26,
    "SANGHIIND.NS": 0.17,
    "SHREECEM.NS": 12.33,
    "STARCEMENT.NS": 0.99,
    "RAMCOCEM.NS": 2.34,
    "UDAICEMENT.NS": 0.14,
    "ULTRACEMCO.NS": 37.97,
}

weights_tyres = {                 # sums to 99.26 as read from screenshot
    "APOLLOTYRE.NS": 18.59,
    "BALKRISIND.NS": 33.81,
    "CEATLTD.NS": 7.17,
    "GOODYEAR.NS": 1.34,
    "JKTYRE.NS": 5.4,
    "KESORAMIND.NS": 0.03,
    "MRF.NS": 31.54,
    "TVSSRICHAK.NS": 1.38,
}

weights_bfsi_diversified = {
    "BAJAJFINSV.NS": 49.83,
    "CHOLAFIN.NS": 6.41,
    "EDELWEISS.NS": 0.44,
    "HDFCAMC.NS": 7.83,
    "HDFCLIFE.NS": 10.34,
    "ICICIGI.NS": 8.17,
    "ICICIPRULI.NS": 9.36,
    "SBILIFE.NS": 7.62
}

weights_infrastructure = {        # screenshot cut off (~7.7% missing; ~21 names at column breaks, e.g. NCC / NBCC / PNC)
    "A2ZINFRA.NS": 0.03,
    "AVPINFRA.NS": 0.04,          # verify
    "AGARIND.NS": 0.18,           # Agarwal Industrial Corp - verify
    "AHLUCONT.NS": 0.68,
    "ASHOKA.NS": 0.66,
    "ATLANTAA.NS": 0.03,
    "BGRENERGY.NS": 0.07,
    "BAJEL.NS": 0.24,
    "BHARATROAD.NS": 0.03,        # Bharat Road Network - verify
    "COROENGG.NS": 0.02,          # Coromandel Engineering - verify
    "DBL.NS": 0.85,
    "EMSLIMITED.NS": 0.43,
    "ENGINERSIN.NS": 1.11,
    "GEPIL.NS": 0.21,             # GE Power India
    "GPTINFRA.NS": 0.18,
    "GRINFRA.NS": 1.23,
    "GAYAPROJ.NS": 0.02,
    "GENERIC.NS": 0.02,           # Generic Engineering & Construction - verify
    "GENSOL.NS": 0.08,
    "HGINFRA.NS": 0.86,
    "ILFSENGG.NS": 0.06,          # verify
    "IRB.NS": 3.37,
    "ISGEC.NS": 0.96,
    "ITDCEM.NS": 1.16,
    "JKIL.NS": 0.63,
    "JYOTISTRUC.NS": 0.24,
    "KEC.NS": 2.56,
    "KNRCON.NS": 0.78,
    "KPENERGY.NS": 0.32,
    "KPIGREEN.NS": 0.99,
    "KPIL.NS": 2.04,
    "KAYCEEI.NS": 0.02,           # Kay Cee Energy & Infra - verify
    "LT.NS": 57.4,
    "MBLINFRA.NS": 0.07,
    "MADHAVINFRA.NS": 0.04,       # verify
    "MANINFRA.NS": 0.69,
    "MARKOLINES.NS": 0.03,        # Markolines Pavement Tech - verify
    "POWERMECH.NS": 1.03,
    "RBMINFRA.NS": 0.04,
    "RKEC.NS": 0.02,              # verify
    "RPPINFRA.NS": 0.09,
    "RACHANA.NS": 0.01,           # Rachana Infrastructure - verify
    "RVNL.NS": 8.86,
    "RAMKY.NS": 0.39,             # Ramky Infrastructure - verify
    "REFEX.NS": 0.03,
    "RELINFRA.NS": 0.15,
    "SEPC.NS": 0.28,
    "SPMLINFRA.NS": 0.14,
    "SADBHAV.NS": 0.02,
    "SADBHIN.NS": 0.02,           # Sadbhav Infrastructure Project
    "SIMPLEXINF.NS": 0.22,
    "SONUINFRA.NS": 0.01,         # verify
    "SWSOLAR.NS": 0.76,
    "TECHNOE.NS": 1.45,
    "VASCONEQ.NS": 0.11,
    "VPRPL.NS": 0.25,             # Vishnu Prakash R Punglia
    "VIVIANA.NS": 0.06,           # Viviana Power Tech - verify
}

weights_ev_battery = {
    "AMARAJABAT.NS": 30.82,
    "EXIDEIND.NS": 33.27,
    "LUMAXIND.NS": 3.68,
    "LUMAXTECH.NS": 2.73,
    "MAHINDCIE.NS": 3.61,
    "MOTHERSON.NS": 14.49,
    "SANDHAR.NS": 3.25,
    "SFL.NS": 2.17,
    "SUBROS.NS": 2.78,
    "UNOLOGIC.NS": 2.10
}

weights_fmcg_personal_care = {
    "COLPAL.NS": 17.59,
    "DABUR.NS": 18.17,
    "EMAMILTD.NS": 6.84,
    "GODREJCP.NS": 19.06,
    "HINDUNILVR.NS": 28.62,
    "MARICO.NS": 9.66
}

weights_beverages = {
    "GODFRYPHLP.NS": 10.75,
    "GODREJAGRO.NS": 2.13,
    "HINDUNILVR.NS": 8.46,
    "MANPASAND.NS": 0.01,
    "RADICO.NS": 7.58,
    "SOMDIST.NS": 2.42,
    "TATACONSUM.NS": 33.47,
    "UBL.NS": 16.28,
    "UNITDSPR.NS": 18.9
}

weights_capital_goods = {
    "AIAENG.NS": 5.64,
    "BHEL.NS": 5.26,
    "CUMMINSIND.NS": 6.39,
    "HAVELLS.NS": 6.58,
    "HINDUSTANAPL.NS": 1.29,
    "KALPATPOWR.NS": 2.86,
    "KEI.NS": 3.72,
    "KSB.NS": 1.34,
    "L&T.NS": 40.75,
    "SIEMENS.NS": 21.68,
    "THERMAX.NS": 4.49
}

weights_railways = {
    "HBLENGINE.NS": 1.24,
    "IRFC.NS": 35.49,
    "IRCON.NS": 6.54,
    "JWL.NS": 6.89,
    "KEC.NS": 1.84,
    "RVNL.NS": 31.86,
    "RAILTEL.NS": 4.22,
    "RITES.NS": 4.83,
    "TEXRAIL.NS": 2.4,
    "TITAGARH.NS": 4.7,
}

weights_sanitation = {
    "CERA.NS": 11.89,
    "HSIL.NS": 1.03,
    "HINDWAREAP.NS": 3.55,
    "JAQUAR.NS": 0.01,
    "PRINCEPIPE.NS": 3.74,
    "SUPREMEIND.NS": 28.77,
    "TRUFLO.NS": 0.45
}

weights_packaged_food = {
    "BRITANNIA.NS": 27.56,
    "DABUR.NS": 12.21,
    "HUL.NS": 26.41,
    "ITC.NS": 17.37,
    "MARICO.NS": 7.92,
    "TATACONSUM.NS": 8.53
}

weights_dairy = {
    "HATSUN.NS": 21.57,
    "HERITGFOOD.NS": 4.85,
    "KRISHNA.NS": 3.04,
    "PARAGMILK.NS": 7.29,
    "PRABHAT.NS": 0.15,
    "UMANGDAIRY.NS": 0.42,
    "VADILALIND.NS": 5.76,
    "NESTLEIND.NS": 56.92
}

weights_packaged_meat = {
    "APEX.NS": 2.89,              # Apex Frozen Foods
    "AVANTIFEED.NS": 78.45,
    "IFBAGRO.NS": 1.0,
    "TASTYBITE.NS": 13.87,
    "VENKEYS.NS": 1.55,
    "WATERBASE.NS": 1.27,
    "ZEALAQUA.NS": 0.98,          # Zeal Aqua - verify
}

weights_hospitality = {
    "PARKHOTELS.NS": 1.8,         # Apeejay Surrendra Park Hotels
    "DELTACORP.NS": 0.13,
    "EIHOTEL.NS": 12.86,
    "EIHAHOTELS.NS": 1.2,         # EIH Associated Hotels
    "HLVLTD.NS": 0.47,
    "INDHOTEL.NS": 64.38,
    "JUNIPER.NS": 3.22,
    "KAMATHOTEL.NS": 0.47,
    "LEMONTREE.NS": 6.09,
    "MHRIL.NS": 3.38,             # Mahindra Holidays & Resorts
    "ORIENTHOT.NS": 1.47,
    "PRAVEG.NS": 0.79,
    "SAMHI.NS": 1.85,
    "SAYAJIHOTL.NS": 0.28,
    "TAJGVK.NS": 1.61,
}

weights_aviation = {
    "INDIGO.NS": 96.67,
    "JETAIRWAYS.NS": 0.19,        # verify
    "SPICEJET.NS": 3.14,
}

weights_media_entertainment = {
    "BALAJITELE.NS": 1.03,
    "DELTACORP.NS": 2.81,
    "ENIL.NS": 0.83,              # Entertainment Network (India)
    "EROSMEDIA.NS": 0.1,          # verify
    "MEDIAMATRIX.NS": 1.28,       # Media Matrix Worldwide - verify
    "MUSICBRD.NS": 0.44,          # Music Broadcast - verify
    "NETWORK18.NS": 9.42,
    "PRIMEFOCUS.NS": 3.79,
    "SAREGAMA.NS": 13.51,
    "SHEMAROO.NS": 0.36,
    "SUNTV.NS": 34.18,
    "TVTODAY.NS": 1.28,
    "TV18BRDCST.NS": 10.55,
    "UFO.NS": 0.37,               # UFO Moviez - verify
    "WONDERLA.NS": 5.69,
    "ZEEL.NS": 13.24,
    "ZEEMEDIA.NS": 1.12,
}

weights_textiles = {
    "AMBIKCO.NS": 0.37,
    "ARVIND.NS": 3.91,
    "BOMDYEING.NS": 0.91,
    "CENTENKA.NS": 0.24,
    "CHEVIOT.NS": 0.29,
    "DOLLAR.NS": 1.1,
    "FILATEX.NS": 0.82,
    "GANECOS.NS": 1.97,
    "GARFIBRES.NS": 4.19,
    "GOCOLORS.NS": 1.87,          # Go Fashion
    "HIMATSEIDE.NS": 0.95,
    "INDTERRAIN.NS": 0.07,
    "ICIL.NS": 2.63,              # Indo Count
    "JINDWORLD.NS": 3.66,
    "KPRMILL.NS": 15.14,
    "KKCL.NS": 1.4,               # Kewal Kiran Clothing
    "KITEX.NS": 1.7,
    "LUXIND.NS": 2.06,
    "MONTECARLO.NS": 0.55,
    "PDSL.NS": 3.0,
    "PAGEIND.NS": 23.16,
    "RSWM.NS": 0.32,
    "RAJAPALAYAM.NS": 0.37,       # Rajapalayam Mills - verify
    "RAYMOND.NS": 4.52,           # verify (Raymond Ltd vs Raymond Lifestyle RAYMONDLSL)
    "RUBYMILLS.NS": 0.32,
    "RUPA.NS": 0.74,
    "SPAL.NS": 0.87,              # S.P. Apparels - verify
    "SFL.NS": 3.77,               # Sheela Foam
    "SIYSIL.NS": 1.5,
    "SUTLEJTEX.NS": 0.29,
    "TRIDENT.NS": 5.1,
    "VTL.NS": 5.7,
    "VISHAL.NS": 0.27,            # Vishal Fabrics - verify
    "WELSPUNLIV.NS": 6.24,
}

weights_real_estate = {           # sums to 97.8 - screenshot font was very small, some digits may be off
    "ANANTRAJ.NS": 3.65,
    "ASHIANA.NS": 0.48,
    "BLKASHYAP.NS": 0.18,
    "BRIGADE.NS": 3.79,
    "CAPACITE.NS": 0.48,
    "DLF.NS": 26.52,
    "EMBDL.NS": 2.31,             # Embassy Developments
    "GODREJPROP.NS": 6.94,
    "HDIL.NS": 0.02,              # delisted - verify
    "KOLTEPATIL.NS": 0.47,
    "LODHA.NS": 18.66,
    "MAHLIFE.NS": 0.96,
    "NCC.NS": 2.16,
    "OBEROIRLTY.NS": 9.25,
    "OMAXE.NS": 0.24,
    "PSPPROJECT.NS": 0.41,
    "PHOENIXLTD.NS": 9.25,
    "PRESTIGE.NS": 7.92,
    "PURVA.NS": 0.96,
    "SOBHA.NS": 2.07,
    "SUNTECK.NS": 0.94,
    "TEXINFRA.NS": 0.13,          # Texmaco Infrastructure - verify
    "VIPULLTD.NS": 0.02,          # verify
}

weights_tea = {
    "MCL.NS": 22.13,
    "JAYSHREETEA.NS": 10.91,
    "TATASTL.NS": 0.01,
    "GOODRICKE.NS": 9.76,
    "HARRMALAYA.NS": 12.59,
    "ASSAMCO.NS": 0.49,
    "WILLIAMSON.NS": 3.18,
    "DHUNTEAIND.NS": 4.92,
    "JAINSTUDIO.NS": 0.03
}

weights_sugar = {
    "ANDHRSUGAR.NS": 0.43,
    "BAJAJHIND.NS": 5.45,
    "BALRAMCHIN.NS": 25.01,
    "BANARISUG.NS": 10.07,        # Bannari Amman Sugars
    "DCMSHRIRAM.NS": 9.12,
    "DALMIASUG.NS": 6.64,
    "DHAMPURSUG.NS": 1.82,
    "DWARKESH.NS": 1.61,
    "EIDPARRY.NS": 7.81,
    "RENUKA.NS": 13.6,
    "TRIVENI.NS": 18.46,
}


weights_ems_waste_recycling = {   # now matches the "TJI Recycling" screenshot (key name kept for compatibility)
    "AWHCL.NS": 3.3,              # Antony Waste Handling Cell
    "CEREBRAINT.NS": 0.1,         # Cerebra Integrated Tech - verify
    "EMSLIMITED.NS": 7.53,
    "ECORECO.NS": 2.83,           # verify
    "ELGIRUBCO.NS": 0.7,
    "FELIX.NS": 0.45,             # Felix Industries - verify
    "GRPLTD.NS": 3.24,
    "GANECOS.NS": 8.58,
    "GRAVITA.NS": 27.99,
    "HARIYASHIP.NS": 0.14,        # Hariyana Ship Breakers - verify
    "IONEXCHANG.NS": 14.86,
    "INDAGRUBBR.NS": 0.7,
    "NILE.NS": 0.98,
    "NUPURRE.NS": 0.89,           # Nupur Recyclers - verify
    "POCL.NS": 3.92,              # Pondy Oxides & Chemicals
    "RACE.NS": 0.94,              # Race Eco Chain - verify
    "TINNARUBR.NS": 3.71,
    "URBANENV.NS": 0.35,          # Urban Enviro Waste Management - verify
    "WABAG.NS": 18.8,
}


# =====================================================================
# SECTORS ADDED FROM THE "TJI ..." SCREENSHOTS (added 2026-10-03)
# Weights are copied from the screenshots as shown.
# "# verify" = Yahoo ticker is from memory / name is old or merged - please check.
# "# screenshot cut off" = list in the screenshot was incomplete, weights < 100.
# =====================================================================

weights_upstream = {
    "HINDOILEXP.NS": 1.53,
    "ONGC.NS": 45.33,
    "OIL.NS": 41.37,
    "RELIANCE.NS": 11.19,
    "SELAN.NS": 0.57,
}

weights_metal_pipes = {
    "APLAPOLLO.NS": 29.11,
    "ELECTCAST.NS": 4.24,
    "GANDHITUBE.NS": 0.5,
    "JINDALSAW.NS": 10.14,
    "MAHSEAMLES.NS": 6.51,
    "MANINDS.NS": 1.22,
    "RATNAMANI.NS": 12.65,
    "SRIPIPES.NS": 0.52,          # Srikalahasthi Pipes - verify
    "SURYAROSNI.NS": 2.76,
    "TATAMETALI.NS": 1.01,        # Tata Metaliks (screenshot: Tata Metal-Amalgamat) - verify
    "TIINDIA.NS": 16.08,
    "WELCORP.NS": 15.27,
}

weights_alcoholic_beverages = {
    "ASALCBR.NS": 1.26,
    "GMBREW.NS": 0.76,
    "GLOBUSSPR.NS": 1.55,
    "IFBAGRO.NS": 0.15,
    "RADICO.NS": 15.57,
    "SDBL.NS": 1.33,              # Som Distilleries & Breweries
    "TI.NS": 2.35,                # Tilaknagar Industries
    "UBL.NS": 25.86,
    "UNITDSPR.NS": 51.18,
}

weights_refractories = {
    "IFGLEXPOR.NS": 6.0,          # IFGL Refractories
    "MORGANITE.NS": 3.2,          # Morganite Crucible (India) - verify
    "NILACHAL.NS": 0.36,          # Nilachal Refractories - verify
    "RHIM.NS": 49.88,
    "VESUVIUS.NS": 40.55,
}

weights_fertilizer = {
    "COROMANDEL.NS": 44.96,
    "FACT.NS": 36.17,
    "GNFC.NS": 1.32,
    "GSFC.NS": 4.38,
    "JPASSOCIAT.NS": 0.18,
    "KSCL.NS": 0.16,              # Kaveri Seed
    "MANGCHEFER.NS": 1.46,
    "NFL.NS": 3.36,
    "RCF.NS": 5.77,
    "SPIC.NS": 1.48,
    "SHREEPUSHK.NS": 0.11,        # Shree Pushkar Chemicals - verify
    "ZUARI.NS": 0.65,             # Zuari Agro Chemicals - verify
}

weights_packaging_films = {
    "COSMOFIRST.NS": 2.92,
    "ESTER.NS": 2.04,
    "GRWRHITECH.NS": 15.71,
    "JINDALPOLY.NS": 5.31,
    "NAHARPOLY.NS": 0.87,
    "POLYPLEX.NS": 6.56,
    "SRF.NS": 60.16,
    "UFLEX.NS": 6.43,
}

weights_life_insurance = {
    "ABCAPITAL.NS": 2.19,
    "BAJAJFINSV.NS": 7.5,
    "HDFCLIFE.NS": 14.49,
    "ICICIPRULI.NS": 7.99,
    "LICI.NS": 48.97,
    "MFSL.NS": 3.83,
    "RELCAPITAL.NS": 0.01,        # Reliance Capital - delisted, verify
    "SBILIFE.NS": 15.03,
}

weights_retail_chains = {
    "ABFRL.NS": 2.8,
    "DMART.NS": 23.13,
    "CESC.NS": 0.14,
    "FRETAIL.NS": 0.01,           # Future Retail - delisted, verify
    "KALYANKJIL.NS": 4.2,
    "METROBRAND.NS": 2.52,
    "PRAXIS.NS": 0.02,            # Praxis Home Retail - verify
    "RELIANCE.NS": 24.1,
    "SHOPERSTOP.NS": 0.52,
    "TITAN.NS": 23.55,
    "TRENT.NS": 17.61,
    "VMART.NS": 0.52,
    "V2RETAIL.NS": 0.53,
    "VIPIND.NS": 0.35,
}

weights_insurance = {             # screenshot cut off (~3% missing)
    "ABCAPITAL.NS": 1.74,
    "BAJAJFINSV.NS": 12.34,
    "GICRE.NS": 5.28,
    "HDFCLIFE.NS": 10.83,
    "ICICIGI.NS": 6.45,
    "ICICIPRULI.NS": 5.97,
    "IDBI.NS": 0.12,
    "LICI.NS": 36.61,
    "MFSL.NS": 2.86,
    "MEDIASSIST.NS": 0.24,
    "NIACL.NS": 1.89,
    "RELCAPITAL.NS": 0.01,        # delisted, verify
    "SBILIFE.NS": 11.24,
    "STARHEALTH.NS": 1.47,
}

weights_private_bank = {
    "AXISBANK.NS": 10.29,
    "FEDERALBNK.NS": 1.45,
    "HDFCBANK.NS": 41.39,
    "ICICIBANK.NS": 28.74,
    "IDFCFIRSTB.NS": 1.28,
    "INDUSINDBK.NS": 1.63,
    "KOTAKBANK.NS": 13.05,
    "RBLBANK.NS": 0.33,
    "SOUTHBANK.NS": 0.19,
    "YESBANK.NS": 1.66,
}

weights_banks = {
    "AXISBANK.NS": 7.0,
    "BANKBARODA.NS": 2.46,
    "BANKINDIA.NS": 1.04,
    "MAHABANK.NS": 0.74,
    "CANBK.NS": 1.7,
    "CENTRALBK.NS": 0.78,
    "CUB.NS": 0.25,
    "FEDERALBNK.NS": 0.98,
    "HDFCBANK.NS": 28.14,
    "ICICIBANK.NS": 19.54,
    "IDBI.NS": 1.74,
    "IDFCFIRSTB.NS": 0.87,
    "INDIANB.NS": 1.49,
    "IOB.NS": 1.51,
    "INDUSINDBK.NS": 1.11,
    "J&KBANK.NS": 0.22,
    "KTKBANK.NS": 0.14,
    "KOTAKBANK.NS": 8.88,
    "PNB.NS": 2.3,
    "PSB.NS": 0.51,
    "RBLBANK.NS": 0.22,
    "SBIN.NS": 14.33,
    "SOUTHBANK.NS": 0.13,
    "UCOBANK.NS": 0.81,
    "UNIONBANK.NS": 1.98,
    "YESBANK.NS": 1.13,
}

weights_plywood = {
    "ARCHIDPLY.NS": 0.59,
    "CENTURYPLY.NS": 53.53,
    "GREENLAM.NS": 21.3,
    "GREENPANEL.NS": 9.81,
    "GREENPLY.NS": 12.33,
    "RUSHIL.NS": 2.21,
    "UNIPLY.NS": 0.23,
}

weights_communication_equipment = {
    "AKSHOPTFBR.NS": 0.07,
    "AVANTEL.NS": 1.52,
    "BIRLACABLE.NS": 0.26,
    "DLINKINDIA.NS": 0.79,
    "GTLINFRA.NS": 1.04,
    "HFCL.NS": 6.3,
    "ITI.NS": 13.02,
    "INDUSTOWER.NS": 50.29,
    "NELCO.NS": 1.1,
    "STLTECH.NS": 2.25,
    "TATACOMM.NS": 15.82,
    "TEJASNET.NS": 7.55,
}

weights_it_product_platform = {
    "AGSTRA.NS": 0.02,            # AGS Transact Technologies - verify
    "AFFLE.NS": 3.62,
    "MAPMYINDIA.NS": 1.49,        # CE Info Systems
    "CARTRADE.NS": 1.22,
    "DATAPATTNS.NS": 1.53,
    "EASEMYTRIP.NS": 0.72,        # Easy Trip Planners
    "ETERNAL.NS": 31.29,
    "NYKAA.NS": 8.26,             # FSN E-Commerce
    "IRCTC.NS": 9.3,
    "INDIAMART.NS": 1.99,
    "INFIBEAM.NS": 0.77,
    "NAUKRI.NS": 14.14,           # Info Edge
    "JUSTDIAL.NS": 1.1,
    "LATENTVIEW.NS": 1.23,
    "MATRIMONY.NS": 0.19,
    "MEDPLUS.NS": 1.44,
    "NAZARA.NS": 1.33,
    "PAYTM.NS": 8.21,             # One97 Communications
    "POLICYBZR.NS": 11.16,        # PB Fintech
    "ROUTE.NS": 0.99,
}

weights_nbfc_deposit_taking = {
    "BAJFINANCE.NS": 47.07,
    "CANFINHOME.NS": 0.77,
    "EQUITASBNK.NS": 0.36,        # screenshot: Equitas Holdings (merged into Equitas SFB) - verify
    "GICHSGFIN.NS": 0.08,
    "HDFCBANK.NS": 24.66,         # screenshot: HDFC-Amalgamated (HDFC Ltd merged into HDFC Bank)
    "HUDCO.NS": 3.6,
    "LICHSGFIN.NS": 2.69,
    "M&MFIN.NS": 3.09,
    "MUTHOOTCAP.NS": 0.04,
    "PNBHOUSING.NS": 1.98,
    "REPCOHOME.NS": 0.19,
    "SHRIRAMCIT.NS": 1.12,        # Shriram City Union (merged into Shriram Finance) - verify
    "SHRIRAMFIN.NS": 10.44,
    "SUNDARMFIN.NS": 3.29,
    "UJJIVANSFB.NS": 0.63,        # screenshot: Ujjivan Fin-Amalgama
}

weights_auto_oem = {
    "ASHOKLEY.NS": 3.9,
    "ATULAUTO.NS": 0.09,
    "BAJAJ-AUTO.NS": 14.18,
    "EICHERMOT.NS": 9.25,
    "FORCEMOT.NS": 0.74,
    "HEROMOTOCO.NS": 4.78,
    "M&M.NS": 20.86,
    "MARUTI.NS": 22.95,
    "SMLISUZU.NS": 0.16,          # SML Isuzu (now SML Mahindra: SMLMAH) - verify
    "TVSMOTOR.NS": 7.37,
    "TMPV.NS": 15.72,             # screenshot: Tata Motors (demerged: TMPV passenger / TMCV commercial)
}

weights_jewellery = {             # screenshot cut off (~6% missing)
    "ASHAPURI.NS": 0.06,          # Ashapuri Gold - verify
    "ASIANSTAR.NS": 0.32,
    "ATLASJEWEL.NS": 0.02,        # Atlas Jewellery India - verify
    "EIGHTYJEW.NS": 0.01,         # Eighty Jewellers - verify
    "GETALONG.NS": 0.01,          # Getalong Enterprise - verify
    "GOLDIAM.NS": 1.07,
    "KALYANKJIL.NS": 12.47,
    "MVGJL.NS": 0.26,             # Manoj Vaibhav Gems
    "MOTISONS.NS": 0.46,
    "PCJEWELLER.NS": 2.3,
    "PNGSL.NS": 0.25,             # PNGS Gargi Fashion Jewellery - verify
    "PARSHVA.NS": 0.05,           # Parshva Enterprises - verify
    "RBZJEWEL.NS": 0.15,
    "RADHIKAJWL.NS": 0.26,
    "RGL.NS": 0.36,               # Renaissance Global
    "SENCO.NS": 1.23,
    "SKYGOLD.NS": 1.26,
    "THANGAMAYL.NS": 1.65,
    "TITAN.NS": 69.98,
    "TBZ.NS": 0.34,
    "UDAYJEW.NS": 0.09,
    "VAIBHAVGBL.NS": 0.99,
}

weights_general_insurance = {     # screenshot cut off (~12% missing)
    "ABCAPITAL.NS": 0.28,
    "BAJAJFINSV.NS": 26.96,
    "GICRE.NS": 21.14,
    "ICICIGI.NS": 25.84,
    "NIACL.NS": 7.58,
    "RELIGARE.NS": 0.59,
    "STARHEALTH.NS": 5.89,
}

weights_holding_companies = {
    "BAJAJHLDNG.NS": 51.12,
    "BALMERLAWR.NS": 0.6,         # Balmer Lawrie Investments - verify
    "BENGALASM.NS": 3.19,         # Bengal & Assam Co - verify
    "BBTC.NS": 4.76,
    "EQUITASBNK.NS": 1.58,        # screenshot: Equitas Holdings - verify
    "JSWHL.NS": 9.99,
    "KICL.NS": 0.72,              # Kalyani Investment - verify
    "KAMAHOLD.NS": 3.2,
    "MAHSCOOTER.NS": 4.71,
    "PILANIINVS.NS": 1.74,
    "RANEHOLDIN.NS": 0.72,
    "SUNDARMHLD.NS": 2.65,
    "TAINWALCHM.NS": 0.08,
    "TATAINVEST.NS": 12.17,
    "UJJIVANSFB.NS": 2.77,        # screenshot: Ujjivan Fin-Amalgama
}

weights_batteries = {
    "ARE&M.NS": 27.7,             # Amara Raja Energy & Mobility
    "EVEREADY.NS": 3.32,
    "EXIDEIND.NS": 46.25,
    "HBLENGINE.NS": 21.15,
    "HIGHENE.NS": 0.69,           # High Energy Batteries - verify
    "NIPPOBATRY.NS": 0.49,        # Indo-National
    "PANAENERGY.NS": 0.39,        # Panasonic Energy India - verify
}

weights_city_gas = {
    "ATGL.NS": 48.15,
    "GUJGASLTD.NS": 20.88,
    "IGL.NS": 20.86,
    "MGL.NS": 10.11,
}

weights_dyes_pigments = {
    "AKSHARCHEM.NS": 1.01,
    "ASAHISONG.NS": 2.28,
    "BHAGERIA.NS": 3.88,
    "CAMEX.NS": 0.22,
    "DYNAMIND.NS": 0.15,          # Dynamic Industries - verify
    "DYNPRO.NS": 2.01,            # Dynemic Products
    "GENPHARMA.NS": 0.61,         # Genpharmasec - verify
    "INDTONERS.NS": 1.5,          # Indian Toners & Developers - verify
    "ISHANCH.NS": 0.49,           # Ishan Dyes and Chemicals - verify
    "KIRIINDUS.NS": 19.85,
    "PODDARPIG.NS": 1.9,
    "SHREEPUSHK.NS": 5.0,         # Shree Pushkar Chemicals - verify
    "SUDARSCHEM.NS": 46.24,
    "VIDHIING.NS": 13.49,         # Vidhi Specialty Food Ingredients
    "VIPULORG.NS": 1.38,
}

weights_speciality_chemicals = {
    "AARTIIND.NS": 8.88,
    "ALKYLAMINE.NS": 5.4,
    "AMAL.NS": 0.51,              # verify
    "ANURAS.NS": 5.2,
    "APCOTEXIND.NS": 1.05,
    "ATUL.NS": 10.69,
    "BALAMINES.NS": 2.54,
    "BLACKROSE.NS": 0.29,
    "CAMLINFINE.NS": 2.0,
    "CHEMBOND.NS": 0.43,
    "CHEMCRUX.NS": 0.1,           # verify
    "CLEAN.NS": 8.09,
    "COCHINMIN.NS": 0.13,
    "DMCC.NS": 0.46,              # verify
    "DAICHIKAR.NS": 0.13,         # Dai-Ichi Karkaria - verify
    "DAIKAFFIL.NS": 0.07,
    "FCL.NS": 1.7,                # Fineotex Chemical
    "FOSECOIND.NS": 1.37,
    "GFLLIMITED.NS": 0.38,
    "GHCL.NS": 3.77,
    "HARDWYN.NS": 0.03,           # Hardcastle & Waud Mfg - verify
    "HEUBACHIND.NS": 0.85,
    "HINDFLUOR.NS": 0.02,         # Hind Fluorocarbons - verify
    "IGPL.NS": 0.84,
    "INDIAGEL.NS": 0.18,          # India Gelatine & Chemicals - verify
    "INDOAMIN.NS": 0.54,
    "INDOKEM.NS": 0.34,           # verify
    "JYOTIRES.NS": 0.95,
    "KANORICHEM.NS": 0.22,
    "KEMISTAR.NS": 0.05,          # verify
    "MANALIPETC.NS": 0.63,
    "MULTIBASE.NS": 0.22,         # verify
    "NARMADAGEL.NS": 0.12,
    "NAVINFLUOR.NS": 13.03,
    "NEOGEN.NS": 2.66,
    "NITTAGELA.NS": 0.39,
    "OMKARCHEM.NS": 0.01,
    "PAUSHAKLTD.NS": 0.96,
    "PLASTIBLEN.NS": 0.29,
    "POLSON.NS": 0.09,            # verify
    "PRIVISCL.NS": 4.37,
    "RAMMINERAL.NS": 0.01,        # Ram Minerals & Chemicals - verify
    "SEYAIND.NS": 0.02,
    "SPLPETRO.NS": 7.26,          # Supreme Petrochem
    "TATVA.NS": 1.04,
    "TINNARUBR.NS": 1.08,
    "VIKASWSP.NS": 0.02,
    "VINATIORGA.NS": 10.25,
    "VINYLINDIA.NS": 0.33,
    "YASHCHEM.NS": 0.03,          # Yash Chemex - verify
}

weights_telecom = {
    "BHARTIARTL.NS": 89.95,
    "MTNL.NS": 0.05,
    "RELIANCE.NS": 1.91,
    "TATACOMM.NS": 1.57,
    "IDEA.NS": 6.51,
}

weights_metals = {
    "HINDALCO.NS": 10.58,
    "HINDCOPPER.NS": 1.52,
    "HINDZINC.NS": 13.6,
    "JSWSTEEL.NS": 18.31,
    "JSL.NS": 3.37,               # Jindal Stainless
    "JINDALSTEL.NS": 6.52,
    "KIOCL.NS": 1.08,
    "LLOYDSME.NS": 4.73,
    "MOIL.NS": 0.47,
    "NMDC.NS": 4.35,
    "NATIONALUM.NS": 2.28,
    "SAIL.NS": 3.42,
    "SANDUMA.NS": 0.5,
    "SARDAEN.NS": 1.32,
    "SHYAMMETL.NS": 1.71,
    "TATASTEEL.NS": 13.56,
    "VEDL.NS": 12.68,
}

weights_innerwear = {
    "DOLLAR.NS": 4.06,
    "LOVABLE.NS": 0.22,
    "LUXIND.NS": 7.59,
    "PAGEIND.NS": 85.42,
    "RUPA.NS": 2.71,
}

weights_power = {
    "GMDCLTD.NS": 1.18,
    "GIPCL.NS": 0.37,             # Gujarat Industries Power
    "DPSCLTD.NS": 0.16,           # India Power Corporation - verify
    "JPPOWER.NS": 1.36,
    "JSWENERGY.NS": 12.38,
    "NTPC.NS": 46.31,
    "NLCINDIA.NS": 4.59,          # Neyveli Lignite
    "RPOWER.NS": 2.28,
    "SJVN.NS": 4.87,
    "TATAPOWER.NS": 16.24,
    "TORNTPOWER.NS": 10.25,
}

weights_paper_board = {
    "ANDHRAPAP.NS": 3.46,
    "BILT.NS": 0.26,              # Ballarpur Industries - verify (delisted)
    "ITC.NS": 60.76,
    "JKPAPER.NS": 13.01,
    "KUANTUM.NS": 2.17,
    "NRAGARWAL.NS": 0.92,         # N R Agarwal Industries - verify
    "ORIENTPPR.NS": 0.56,
    "SESHAPAPER.NS": 3.99,
    "TNPL.NS": 2.17,              # TN Newsprints
    "TRIDENT.NS": 5.85,
    "WSTCSTPAPR.NS": 6.84,        # West Coast Paper
}

weights_paint_manufacturers = {
    "AKZOINDIA.NS": 5.05,
    "ASIANPAINT.NS": 68.49,
    "BERGEPAINT.NS": 18.1,
    "INDIGOPNTS.NS": 1.46,
    "KANSAINER.NS": 6.05,
    "MRF.NS": 0.15,
    "SIRCA.NS": 0.43,
    "SHALPAINTS.NS": 0.28,
}

weights_fmcg = {
    "ADFFOODS.NS": 0.13,
    "BAJAJCON.NS": 0.11,          # Bajaj Corp (now Bajaj Consumer Care)
    "BBTC.NS": 0.62,
    "BRITANNIA.NS": 5.92,
    "COLPAL.NS": 3.21,
    "DFMFOODS.NS": 0.12,
    "DABUR.NS": 4.42,
    "DODLA.NS": 0.34,
    "EMAMILTD.NS": 1.25,
    "FCONSUMER.NS": 0.01,         # Future Consumer - verify
    "GODREJCP.NS": 5.86,
    "GODREJIND.NS": 1.84,
    "GOODRICKE.NS": 0.02,
    "HATSUN.NS": 1.01,
    "HINDUNILVR.NS": 26.33,
    "ITC.NS": 25.53,
    "JYOTHYLAB.NS": 0.61,
    "KRBL.NS": 0.32,
    "LTFOODS.NS": 0.63,
    "MARICO.NS": 4.2,
    "NESTLEIND.NS": 10.8,
    "PARAGMILK.NS": 0.1,
    "PRABHAT.NS": 0.05,
    "DIAMONDYD.NS": 0.13,         # Prataap Snacks - verify
    "RELAXO.NS": 0.52,
    "SHK.NS": 0.13,               # S H Kelkar
    "TATACOFFEE.NS": 0.32,        # merged into Tata Consumer - verify
    "TATACONSUM.NS": 4.92,
    "ZYDUSWELL.NS": 0.54,
}

weights_electrical_appliances = {
    "AMBER.NS": 6.98,
    "BAJAJELEC.NS": 1.71,
    "BLUESTARCO.NS": 6.42,
    "CROMPTON.NS": 6.68,
    "DIXON.NS": 22.67,
    "FINCABLES.NS": 4.07,
    "FORBESCO.NS": 0.09,
    "HAVELLS.NS": 28.27,
    "IFBIND.NS": 1.58,
    "JCHAC.NS": 1.29,             # Johnson Controls-Hitachi AC
    "MIRCELECTR.NS": 0.08,
    "ORIENTELEC.NS": 1.35,
    "SYMPHONY.NS": 2.19,
    "VGUARD.NS": 4.58,
    "VOLTAS.NS": 8.05,
    "WHIRLPOOL.NS": 3.99,
}

weights_transformers = {
    "AKANKSHA.NS": 0.49,          # Akanksha Power & Infra - verify
    "ALFATRANSF.NS": 0.16,
    "BBL.NS": 8.87,               # Bharat Bijlee
    "INDOTECH.NS": 6.72,
    "MARSONS.NS": 8.88,
    "SHILCTECH.NS": 11.47,
    "STARDELTA.NS": 0.5,          # Star Delta Transformers - verify
    "SUPREMEPWR.NS": 0.75,        # Supreme Power Equipment - verify
    "TARIL.NS": 42.36,
    "VOLTAMP.NS": 19.79,
}

weights_bearings = {
    "BIMETAL.NS": 0.22,           # Bimetal Bearings - verify
    "GALAXYBRNG.NS": 0.28,        # Galaxy Bearings - verify
    "MENONBE.NS": 0.43,
    "NRBBEARING.NS": 2.12,
    "SKFINDIA.NS": 22.76,
    "SNLBEARING.NS": 0.16,        # SNL Bearings - verify
    "SCHAEFFLER.NS": 61.92,
    "TIMKEN.NS": 12.12,
}

weights_wires_cables = {
    "BIRLACABLE.NS": 0.21,
    "CORDSCABLE.NS": 0.09,
    "DYNAMICCABLES.NS": 0.6,      # verify
    "FINCABLES.NS": 5.87,
    "HAVELLS.NS": 40.76,
    "KEI.NS": 11.69,
    "PLAZACABLE.NS": 0.1,         # Plaza Wires - verify
    "POLYCAB.NS": 33.21,
    "PRECWIRE.NS": 1.03,
    "RRKABEL.NS": 4.57,
    "RAMRATNA.NS": 1.12,
    "UNIVCABLES.NS": 0.75,
}

weights_home_finance = {          # screenshot cut off (~11% missing, 1 name at top)
    "AAVAS.NS": 10.09,
    "APTUS.NS": 9.15,
    "CANFINHOME.NS": 5.4,
    "GICHSGFIN.NS": 0.56,
    "HOMEFIRST.NS": 5.44,
    "HUDCO.NS": 12.63,
    "INDIASHLTR.NS": 5.36,
    "LICHSGFIN.NS": 18.88,
    "PNBHOUSING.NS": 13.91,
    "REPCOHOME.NS": 1.31,
    "SRGHOUSING.NS": 0.3,
    "SAMMAANCAP.NS": 5.69,
    "STARHFL.NS": 0.15,           # Star Housing Finance - verify
}

weights_pharma_api_crams = {
    "AARTIDRUGS.NS": 0.8,
    "ACUTAAS.NS": 2.63,
    "ALIVUS.NS": 3.21,
    "BLUEJET.NS": 3.71,
    "COHANCE.NS": 6.93,
    "CONCORDBIO.NS": 4.42,
    "DCAL.NS": 0.88,              # Dishman Carbogen Amcis
    "DIVISLAB.NS": 37.43,
    "GLAND.NS": 6.5,
    "GRANULES.NS": 2.97,
    "HIKAL.NS": 1.25,
    "IOLCP.NS": 0.47,
    "JUBLPHARMA.NS": 3.72,
    "LAURUSLABS.NS": 8.2,
    "MOREPENLAB.NS": 0.69,
    "NEULANDLAB.NS": 3.74,
    "SMSPHARMA.NS": 0.49,
    "SEQUENT.NS": 0.86,
    "SHILPAMED.NS": 1.63,
    "SOLARA.NS": 0.63,
    "SUPRIYA.NS": 1.5,
    "SYNGENE.NS": 7.33,
    "VIVIMEDLAB.NS": 0.01,        # Vivimed Labs - verify
}

weights_glass_products = {
    "ASAHIINDIA.NS": 47.55,
    "BILVYAPAR.NS": 0.11,         # BIL Vyapar - verify
    "BORORENEW.NS": 21.53,
    "EMPIND.NS": 2.07,            # Empire Industries - verify
    "GMMPFAUDLR.NS": 15.09,
    "HALDYNGL.NS": 1.63,
    "HINDNATGLS.NS": 0.52,
    "INSILCO.NS": 0.17,           # verify
    "LAOPALA.NS": 8.22,
    "SGSEKURIT.NS": 3.07,         # Saint-Gobain Sekurit India - verify
    "TRIVENIGLS.NS": 0.05,        # Triveni Glass - verify
}

weights_microfinance = {
    "ARMANFIN.NS": 4.18,
    "CREDITACC.NS": 45.85,
    "FUSION.NS": 4.27,
    "MASFIN.NS": 13.87,
    "MUTHOOTMF.NS": 6.62,
    "SPANDANA.NS": 5.17,
    "UJJIVANSFB.NS": 20.04,
}

weights_ems_electronics = {       # electronics manufacturing services (NOT the recycling list above)
    "AMBER.NS": 12.73,
    "AVALON.NS": 2.79,
    "CENTUM.NS": 1.31,
    "CYIENTDLM.NS": 2.0,
    "DIXON.NS": 42.63,
    "EPACK.NS": 1.98,
    "ELIN.NS": 0.35,
    "KAYNES.NS": 16.79,
    "PGEL.NS": 13.98,
    "SYRMA.NS": 4.53,
    "VIRTUOSO.NS": 0.92,          # Virtuoso Optoelectronics - verify
}

weights_asset_management = {
    "360ONE.NS": 13.81,
    "ABCAPITAL.NS": 1.71,
    "ABSLAMC.NS": 7.31,
    "ANANDRATHI.NS": 6.02,
    "EDELWEISS.NS": 0.07,
    "HDFCAMC.NS": 33.62,
    "JMFINANCIL.NS": 0.11,
    "LTF.NS": 0.74,
    "MOTILALOFS.NS": 4.28,
    "NAM-INDIA.NS": 14.28,
    "NUVAMA.NS": 8.43,
    "PRUDENT.NS": 3.63,
    "SHRIRAMAMC.NS": 0.22,        # Shriram AMC - verify
    "SUNDARMFIN.NS": 0.4,
    "UTIAMC.NS": 5.38,
}

weights_tiles = {
    "ASIANTILES.NS": 3.85,        # Asian Granito India - verify
    "CERA.NS": 8.56,
    "EXXARO.NS": 1.58,
    "KAJARIACER.NS": 74.67,
    "ORIENTBELL.NS": 2.1,
    "SOMANYCERA.NS": 9.24,
}

weights_oil_refiners = {
    "BPCL.NS": 7.29,
    "CHENNPETRO.NS": 0.59,
    "HINDPETRO.NS": 4.54,
    "IOC.NS": 10.94,
    "MRPL.NS": 1.55,
    "ONGC.NS": 16.18,
    "RELIANCE.NS": 58.91,
}

weights_rating_agencies = {
    "CRISIL.NS": 77.74,
    "CARERATING.NS": 8.52,
    "ICRA.NS": 13.74,
}
