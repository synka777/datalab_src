-- Modèle OMP pour Oracle (35 tables). À lancer connecté en tant que OMP.
SET DEFINE OFF
SET SQLBLANKLINES ON
WHENEVER SQLERROR EXIT FAILURE ROLLBACK

CREATE TABLE acti (
    acti VARCHAR2(12 CHAR) NOT NULL,
    lib VARCHAR2(25 CHAR),
    fm0_amm VARCHAR2(3 CHAR),
    fm1_amm VARCHAR2(3 CHAR),
    fm0_amt VARCHAR2(3 CHAR),
    fm1_amt VARCHAR2(3 CHAR),
    fm0_azt VARCHAR2(3 CHAR),
    fm1_azt VARCHAR2(3 CHAR),
    fm0_apt VARCHAR2(3 CHAR),
    fm1_apt VARCHAR2(3 CHAR),
    fm0_apr VARCHAR2(3 CHAR),
    fm1_apr VARCHAR2(3 CHAR),
    dcpg1 VARCHAR2(3 CHAR),
    dcpg2 VARCHAR2(3 CHAR),
    fmme1 VARCHAR2(3 CHAR),
    fmme2 VARCHAR2(3 CHAR),
    typlot VARCHAR2(2 CHAR),
    tarif VARCHAR2(8 CHAR),
    utile VARCHAR2(1 CHAR),
    unc1 NUMBER(1),
    unc2 NUMBER(1),
    unc3 NUMBER(1),
    unc4 NUMBER(1),
    unc5 NUMBER(1),
    unc6 NUMBER(1),
    unc7 NUMBER(1),
    unc8 NUMBER(1),
    emba VARCHAR2(6 CHAR),
    CONSTRAINT acti_pk PRIMARY KEY (acti)
);

CREATE TABLE agen (
    agen VARCHAR2(8 CHAR) NOT NULL,
    agenp NUMBER(4),
    socemp VARCHAR2(10 CHAR),
    socuti VARCHAR2(10 CHAR),
    socint VARCHAR2(10 CHAR),
    typc_age VARCHAR2(2 CHAR),
    typc_ag2 VARCHAR2(2 CHAR),
    nom VARCHAR2(50 CHAR),
    prenom VARCHAR2(20 CHAR),
    adr1 VARCHAR2(100 CHAR),
    adr2 VARCHAR2(100 CHAR),
    adr3 VARCHAR2(100 CHAR),
    cp VARCHAR2(7 CHAR),
    ville VARCHAR2(26 CHAR),
    pays NUMBER(3),
    region VARCHAR2(5 CHAR),
    telph VARCHAR2(21 CHAR),
    telph2 VARCHAR2(21 CHAR),
    libtel2 VARCHAR2(25 CHAR),
    telph3 VARCHAR2(21 CHAR),
    libtel3 VARCHAR2(25 CHAR),
    dtn DATE,
    dtdeb DATE,
    dtfin DATE,
    dtperm DATE,
    numperm VARCHAR2(12 CHAR),
    dtperm2 DATE,
    permpar VARCHAR2(26 CHAR),
    dtpas DATE,
    numpas VARCHAR2(12 CHAR),
    fcta VARCHAR2(2 CHAR),
    fm0_age VARCHAR2(3 CHAR),
    fm1_age VARCHAR2(3 CHAR),
    trac VARCHAR2(8 CHAR),
    remq VARCHAR2(8 CHAR),
    coutj NUMBER(17,9),
    couth NUMBER(17,9),
    telcod NUMBER(6),
    npermi VARCHAR2(12 CHAR),
    dpermi DATE,
    utile VARCHAR2(1 CHAR),
    fm0_cvo VARCHAR2(3 CHAR),
    fm1_cvo VARCHAR2(3 CHAR),
    connexion VARCHAR2(64 CHAR),
    flotte VARCHAR2(1 CHAR),
    parc VARCHAR2(5 CHAR),
    cltptg VARCHAR2(10 CHAR),
    ptlgg VARCHAR2(10 CHAR),
    tdsccodesite NUMBER(4),
    tdsccodesociete VARCHAR2(4 CHAR),
    email VARCHAR2(64 CHAR),
    is_user NUMBER(1),
    agce_def VARCHAR2(10 CHAR),
    remq2 VARCHAR2(8 CHAR),
    is_hold_ref NUMBER(1),
    clecom NUMBER(9),
    cath VARCHAR2(13 CHAR),
    id_gedmouv VARCHAR2(64 CHAR),
    CONSTRAINT agen_pk PRIMARY KEY (agen)
);

CREATE TABLE clcm (
    clt VARCHAR2(10 CHAR) NOT NULL,
    dtdeb DATE NOT NULL,
    dtfin DATE,
    refcontrat VARCHAR2(64 CHAR),
    CONSTRAINT clcm_pk PRIMARY KEY (clt, dtdeb)
);

CREATE TABLE clts (
    clt VARCHAR2(10 CHAR) NOT NULL,
    motcle VARCHAR2(12 CHAR),
    ens1 VARCHAR2(40 CHAR),
    ens2 VARCHAR2(40 CHAR),
    ens3 VARCHAR2(40 CHAR),
    adr1 VARCHAR2(40 CHAR),
    adr2 VARCHAR2(40 CHAR),
    adr3 VARCHAR2(40 CHAR),
    cp VARCHAR2(7 CHAR),
    ville VARCHAR2(26 CHAR),
    pays NUMBER(3),
    zgeo VARCHAR2(5 CHAR),
    region VARCHAR2(5 CHAR),
    telint VARCHAR2(4 CHAR),
    telph VARCHAR2(21 CHAR),
    telcp VARCHAR2(21 CHAR),
    telex VARCHAR2(10 CHAR),
    acom VARCHAR2(8 CHAR),
    modrgt NUMBER(2),
    delrgt NUMBER(6),
    typrgt NUMBER(3),
    codeban VARCHAR2(5 CHAR),
    codegui VARCHAR2(5 CHAR),
    numcompte VARCHAR2(11 CHAR),
    clerib VARCHAR2(2 CHAR),
    agence VARCHAR2(24 CHAR),
    intit VARCHAR2(24 CHAR),
    fac_clt VARCHAR2(10 CHAR),
    rgt_clt VARCHAR2(10 CHAR),
    dtapp DATE,
    obsfc VARCHAR2(75 CHAR),
    typc_cmc VARCHAR2(2 CHAR),
    typc_dgp VARCHAR2(2 CHAR),
    acti VARCHAR2(12 CHAR),
    socf VARCHAR2(10 CHAR),
    solv VARCHAR2(2 CHAR),
    arnd VARCHAR2(2 CHAR),
    fm0_tcl VARCHAR2(3 CHAR),
    fm1_tcl VARCHAR2(3 CHAR),
    fm0_scl VARCHAR2(3 CHAR),
    fm1_scl VARCHAR2(3 CHAR),
    fm0_ent VARCHAR2(3 CHAR),
    fm1_ent VARCHAR2(3 CHAR),
    nomexp VARCHAR2(20 CHAR),
    posexp VARCHAR2(4 CHAR),
    telexp VARCHAR2(21 CHAR),
    tcpexp VARCHAR2(21 CHAR),
    tlxexp VARCHAR2(10 CHAR),
    comexp VARCHAR2(75 CHAR),
    comcpt VARCHAR2(75 CHAR),
    enccde NUMBER(17,9),
    encmax NUMBER(17,9),
    encfac NUMBER(17,9),
    enccpt NUMBER(17,9),
    compta VARCHAR2(1 CHAR),
    icg VARCHAR2(16 CHAR),
    pte VARCHAR2(10 CHAR),
    ptd VARCHAR2(10 CHAR),
    prst VARCHAR2(12 CHAR),
    clecom NUMBER(9),
    nii VARCHAR2(15 CHAR),
    cltpte VARCHAR2(10 CHAR),
    cltptd VARCHAR2(10 CHAR),
    cedex VARCHAR2(26 CHAR),
    tarif VARCHAR2(8 CHAR),
    pfet VARCHAR2(8 CHAR),
    jurid VARCHAR2(32 CHAR),
    capital NUMBER(22,2),
    regcom VARCHAR2(32 CHAR),
    siret VARCHAR2(25 CHAR),
    ape VARCHAR2(20 CHAR),
    dvfac VARCHAR2(3 CHAR),
    socrec VARCHAR2(10 CHAR),
    mtgar NUMBER(17,9),
    lpaj VARCHAR2(5 CHAR),
    rlv VARCHAR2(1 CHAR),
    nblgb NUMBER(1),
    maxot NUMBER(2),
    acso VARCHAR2(12 CHAR),
    telcod NUMBER(6),
    artr VARCHAR2(3 CHAR),
    sctc VARCHAR2(5 CHAR),
    maxfac NUMBER(12,2),
    typ2_rlc VARCHAR2(2 CHAR),
    typc_ktn VARCHAR2(2 CHAR),
    typc_kti VARCHAR2(2 CHAR),
    seuilkms NUMBER(17,9),
    dtcde1 DATE,
    dtcde2 DATE,
    dtmodif DATE,
    typc_mdf VARCHAR2(2 CHAR),
    typc_mdt VARCHAR2(2 CHAR),
    typc_pfa VARCHAR2(2 CHAR),
    icgp VARCHAR2(16 CHAR),
    lcpf VARCHAR2(5 CHAR),
    encais VARCHAR2(1 CHAR),
    typ2_syn VARCHAR2(2 CHAR),
    bonasg VARCHAR2(1 CHAR),
    trjt VARCHAR2(12 CHAR),
    trjtc VARCHAR2(10 CHAR),
    ean VARCHAR2(18 CHAR),
    cltf VARCHAR2(10 CHAR),
    mmex VARCHAR2(12 CHAR),
    agen VARCHAR2(8 CHAR),
    srve VARCHAR2(4 CHAR),
    typc_clt VARCHAR2(2 CHAR),
    sustax VARCHAR2(1 CHAR),
    vl1 VARCHAR2(4 CHAR),
    vftrf VARCHAR2(1 CHAR),
    dttrf DATE,
    fm0_com VARCHAR2(3 CHAR),
    fm1_com VARCHAR2(3 CHAR),
    utile VARCHAR2(1 CHAR),
    onrec VARCHAR2(1 CHAR),
    nic VARCHAR2(5 CHAR),
    siege_clt VARCHAR2(10 CHAR),
    siren VARCHAR2(20 CHAR),
    fma_cvt VARCHAR2(4 CHAR),
    fma_ccp VARCHAR2(4 CHAR),
    valmo_atl VARCHAR2(1 CHAR),
    valar_atl VARCHAR2(1 CHAR),
    pfi_atl VARCHAR2(1 CHAR),
    cpt_atl VARCHAR2(1 CHAR),
    f_vtor_atl VARCHAR2(1 CHAR),
    f_vtar_atl VARCHAR2(1 CHAR),
    f_vh_atl VARCHAR2(1 CHAR),
    notes_atl VARCHAR2(2000 CHAR),
    obsliv_atl VARCHAR2(2000 CHAR),
    obsfac_atl VARCHAR2(2000 CHAR),
    code_r_d VARCHAR2(16 CHAR),
    is_hold_by_trigger NUMBER(1),
    iban VARCHAR2(34 CHAR),
    bic VARCHAR2(11 CHAR),
    langue VARCHAR2(3 CHAR),
    echpal VARCHAR2(1 CHAR),
    f_agce_atl VARCHAR2(1 CHAR),
    vl2 VARCHAR2(4 CHAR),
    id_norme_lavage NUMBER(9),
    impro_atl NUMBER(1),
    activer_adr_manuelle NUMBER(1) NOT NULL,
    nii_exo VARCHAR2(15 CHAR),
    sinari_id VARCHAR2(16 CHAR),
    unta VARCHAR2(4 CHAR),
    fe_adresse VARCHAR2(125 CHAR),
    fe_type_adresse VARCHAR2(4 CHAR),
    fe_ref_acheteur VARCHAR2(255 CHAR),
    CONSTRAINT clts_pk PRIMARY KEY (clt)
);

CREATE TABLE com (
    clecom NUMBER(9) NOT NULL,
    pays NUMBER(3),
    regd NUMBER(4),
    lieu1 NUMBER(4),
    lieu2 NUMBER(3),
    ortho NUMBER(1),
    cp VARCHAR2(7 CHAR),
    insee VARCHAR2(8 CHAR),
    tptd NUMBER(3),
    indice NUMBER(9),
    ville VARCHAR2(26 CHAR),
    zgeo VARCHAR2(5 CHAR),
    ztro NUMBER(3),
    region VARCHAR2(5 CHAR),
    cleopti NUMBER(6),
    clemic VARCHAR2(10 CHAR),
    zcarto NUMBER(6),
    cpand VARCHAR2(7 CHAR),
    utile VARCHAR2(1 CHAR),
    libpays VARCHAR2(25 CHAR),
    CONSTRAINT com_pk PRIMARY KEY (clecom)
);

CREATE TABLE fami (
    pref VARCHAR2(3 CHAR) NOT NULL,
    fm0 VARCHAR2(3 CHAR) NOT NULL,
    fm1 VARCHAR2(3 CHAR) NOT NULL,
    lib VARCHAR2(25 CHAR),
    motcle VARCHAR2(12 CHAR),
    f0 NUMBER(3),
    f1 NUMBER(3),
    icg VARCHAR2(16 CHAR),
    couth NUMBER(17,9),
    coutk NUMBER(17,9),
    v0 VARCHAR2(128 CHAR),
    calc_h_t NUMBER(1),
    calc_jour NUMBER(1),
    calc_h_r NUMBER(1),
    calc_h_dd NUMBER(1),
    calc_h_ds NUMBER(1),
    calc_h_c NUMBER(1),
    calc_kms NUMBER(1),
    h_theo_acti_jour NUMBER(1),
    CONSTRAINT fami_pk PRIMARY KEY (pref, fm0, fm1)
);

CREATE TABLE ftec (
    pref VARCHAR2(3 CHAR) NOT NULL,
    fm0 VARCHAR2(3 CHAR) NOT NULL,
    fm1 VARCHAR2(3 CHAR) NOT NULL,
    fm2 VARCHAR2(3 CHAR) NOT NULL,
    lib VARCHAR2(25 CHAR),
    motcle VARCHAR2(12 CHAR),
    f0 NUMBER(3),
    f1 NUMBER(3),
    f2 NUMBER(3),
    coutkm NUMBER(17,9),
    coutj NUMBER(17,9),
    couth NUMBER(17,9),
    CONSTRAINT ftec_pk PRIMARY KEY (pref, fm0, fm1, fm2)
);

CREATE TABLE litg (
    litg VARCHAR2(4 CHAR) NOT NULL,
    lib VARCHAR2(25 CHAR),
    code_externe VARCHAR2(64 CHAR),
    fm0_ltg VARCHAR2(3 CHAR),
    fm1_ltg VARCHAR2(3 CHAR),
    CONSTRAINT litg_pk PRIMARY KEY (litg)
);

CREATE TABLE litg_nat (
    nature VARCHAR2(8 CHAR) NOT NULL,
    lib VARCHAR2(64 CHAR),
    commentaire VARCHAR2(2000 CHAR),
    nivint NUMBER(1),
    utile VARCHAR2(1 CHAR),
    CONSTRAINT litg_nat_pk PRIMARY KEY (nature)
);

CREATE TABLE lstv (
    id_lstv NUMBER(9) NOT NULL,
    pref VARCHAR2(16 CHAR) NOT NULL,
    motcle VARCHAR2(16 CHAR) NOT NULL,
    lib VARCHAR2(64 CHAR),
    img BLOB,
    couleur NUMBER(12),
    isomp NUMBER(1),
    valeurnum NUMBER(9),
    valeurchaine VARCHAR2(16 CHAR),
    CONSTRAINT lstv_pk PRIMARY KEY (id_lstv)
);

CREATE TABLE ltgo (
    ltgo NUMBER(9) NOT NULL,
    seqc NUMBER(9),
    ot NUMBER(9),
    ortr NUMBER(9),
    dte DATE,
    litg VARCHAR2(4 CHAR),
    mtltg NUMBER(17,9),
    mtrbs NUMBER(17,9),
    mtass NUMBER(17,9),
    etatfin VARCHAR2(1 CHAR),
    refltg VARCHAR2(64 CHAR),
    commentaire VARCHAR2(2000 CHAR),
    comfac VARCHAR2(2000 CHAR),
    interlocuteur VARCHAR2(32 CHAR),
    nature VARCHAR2(8 CHAR),
    avisoufr VARCHAR2(4 CHAR),
    dtavisoufr DATE,
    dtfac DATE,
    ean VARCHAR2(18 CHAR),
    emetfac VARCHAR2(10 CHAR),
    mtfac NUMBER(9,2),
    mtrepercut NUMBER(9,2),
    numfac VARCHAR2(16 CHAR),
    qte NUMBER(9,3),
    qtecoli NUMBER(9,3),
    unite VARCHAR2(2 CHAR),
    mtassprv NUMBER(9,2),
    mtltgprv NUMBER(9,2),
    mtrbsprv NUMBER(9,2),
    mtrepercutprv NUMBER(9,2),
    interlocuteur_interne VARCHAR2(8 CHAR),
    dt_cloture DATE,
    commentaire_client VARCHAR2(2000 CHAR),
    commentaire2 VARCHAR2(2000 CHAR),
    lstv_litige_decl NUMBER(9),
    lstv_litige_resp NUMBER(9),
    dtemtltg DATE,
    refmtltg VARCHAR2(64 CHAR),
    dtemtrbs DATE,
    refmtrbs VARCHAR2(64 CHAR),
    dtemtass DATE,
    refmtrep VARCHAR2(64 CHAR),
    dtemtrep DATE,
    refmtass VARCHAR2(64 CHAR),
    mtavoir NUMBER(17,9),
    mtavoirrep NUMBER(17,9),
    dtemtavoir DATE,
    dtemtavoirrep DATE,
    refmtavoir VARCHAR2(64 CHAR),
    refmtavoirrep VARCHAR2(64 CHAR),
    lstv_statut_perso NUMBER(9),
    CONSTRAINT ltgo_pk PRIMARY KEY (ltgo)
);

CREATE TABLE mtfa (
    id_mtfa NUMBER(9) NOT NULL,
    mtfa_type NUMBER(9),
    mtfa_lib VARCHAR2(64 CHAR),
    CONSTRAINT mtfa_pk PRIMARY KEY (id_mtfa)
);

CREATE TABLE ortr (
    ortr NUMBER(9) NOT NULL,
    dtdosi DATE,
    hdosi NUMBER(17,9),
    pord VARCHAR2(8 CHAR),
    dord VARCHAR2(10 CHAR),
    ndord VARCHAR2(26 CHAR),
    acom VARCHAR2(8 CHAR),
    apaf VARCHAR2(8 CHAR),
    typc_mrd VARCHAR2(2 CHAR),
    dtdos DATE,
    hdos NUMBER(17,9),
    typc_ncd VARCHAR2(2 CHAR),
    contrat VARCHAR2(8 CHAR),
    typc_prv VARCHAR2(2 CHAR),
    refdos VARCHAR2(64 CHAR),
    typc_ncp VARCHAR2(2 CHAR),
    cdeclt VARCHAR2(64 CHAR),
    refcde VARCHAR2(64 CHAR),
    ot NUMBER(9),
    otra NUMBER(9),
    otap NUMBER(9),
    etatc VARCHAR2(1 CHAR),
    etatr VARCHAR2(1 CHAR),
    typc_nto VARCHAR2(2 CHAR),
    typc_mtx VARCHAR2(2 CHAR),
    taxa VARCHAR2(2 CHAR),
    acti VARCHAR2(12 CHAR),
    prst VARCHAR2(12 CHAR),
    refot VARCHAR2(64 CHAR),
    typc_trj VARCHAR2(2 CHAR),
    alre VARCHAR2(1 CHAR),
    inter VARCHAR2(1 CHAR),
    exprt VARCHAR2(1 CHAR),
    kmsp NUMBER(5),
    tpsp NUMBER(17,9),
    nbjp NUMBER(17,9),
    trjt VARCHAR2(12 CHAR),
    trjtc VARCHAR2(10 CHAR),
    typc_ncht VARCHAR2(2 CHAR),
    dtce1 DATE,
    seqce NUMBER(9),
    seqcd NUMBER(9),
    ean VARCHAR2(18 CHAR),
    lib VARCHAR2(100 CHAR),
    libqte VARCHAR2(20 CHAR),
    typlot VARCHAR2(2 CHAR),
    otg NUMBER(9),
    socf VARCHAR2(10 CHAR),
    clt VARCHAR2(10 CHAR),
    exp VARCHAR2(10 CHAR),
    cmr VARCHAR2(64 CHAR),
    recep VARCHAR2(64 CHAR),
    attach VARCHAR2(64 CHAR),
    bsd VARCHAR2(64 CHAR),
    bord VARCHAR2(64 CHAR),
    typc_mdf VARCHAR2(2 CHAR),
    dttf DATE,
    dtfac DATE,
    fac NUMBER(10),
    tarif VARCHAR2(8 CHAR),
    mtnet NUMBER(17,9),
    kmsta NUMBER(9,3),
    etatf VARCHAR2(1 CHAR),
    etatt VARCHAR2(1 CHAR),
    typc_pfa VARCHAR2(2 CHAR),
    nbchg NUMBER(2),
    nbliv NUMBER(2),
    scontrat VARCHAR2(4 CHAR),
    taxe NUMBER(9),
    titr VARCHAR2(12 CHAR),
    libqter VARCHAR2(20 CHAR),
    kmsmic NUMBER(5),
    kmscnr NUMBER(5),
    kmsfem NUMBER(5),
    kmsfec NUMBER(5),
    typc_agd VARCHAR2(2 CHAR),
    typc_mdt VARCHAR2(2 CHAR),
    dttax DATE,
    etatde NUMBER(1),
    pointe VARCHAR2(1 CHAR),
    dttrj DATE,
    agenu VARCHAR2(8 CHAR),
    typtar VARCHAR2(1 CHAR),
    colis VARCHAR2(1 CHAR),
    debours NUMBER(2),
    etatbo NUMBER(7),
    crt NUMBER(1),
    avoir NUMBER(9),
    dtstat DATE,
    facavo NUMBER(10),
    nbpt2 NUMBER(2),
    nbchg2 NUMBER(2),
    nbliv2 NUMBER(2),
    etatv VARCHAR2(1 CHAR),
    etatca VARCHAR2(1 CHAR),
    etatcum VARCHAR2(1 CHAR),
    vftrf VARCHAR2(1 CHAR),
    dttrf DATE,
    mmexn VARCHAR2(12 CHAR),
    tipf VARCHAR2(12 CHAR),
    cldv NUMBER(9),
    clecomf NUMBER(9),
    typtp NUMBER(1),
    etatdup VARCHAR2(1 CHAR),
    etatcnf VARCHAR2(1 CHAR),
    zecoe VARCHAR2(5 CHAR),
    zecod VARCHAR2(5 CHAR),
    ve VARCHAR2(26 CHAR),
    vd VARCHAR2(26 CHAR),
    rege VARCHAR2(5 CHAR),
    regd VARCHAR2(5 CHAR),
    dtcd1 DATE,
    etatbenne NUMBER(1),
    etatnote NUMBER(1),
    edtrecep VARCHAR2(1 CHAR),
    kmstp NUMBER(6),
    ddev NUMBER(9),
    agce VARCHAR2(10 CHAR),
    calloff VARCHAR2(64 CHAR),
    ttr VARCHAR2(64 CHAR),
    typ2_cst VARCHAR2(3 CHAR),
    refomp VARCHAR2(128 CHAR),
    chkkmsta NUMBER(1),
    affaire_id NUMBER(9),
    contrat2 VARCHAR2(8 CHAR),
    scontrat2 VARCHAR2(4 CHAR),
    id_contrat_ligne NUMBER(9),
    CONSTRAINT ortr_pk PRIMARY KEY (ortr)
);

CREATE TABLE otsu (
    ortr NUMBER(9) NOT NULL,
    dtdosi DATE,
    hdosi NUMBER(17,9),
    pord VARCHAR2(8 CHAR),
    dord VARCHAR2(10 CHAR),
    typc_ncd VARCHAR2(2 CHAR),
    contrat VARCHAR2(8 CHAR),
    refcde VARCHAR2(64 CHAR),
    ot NUMBER(9),
    typc_nto VARCHAR2(2 CHAR),
    taxa VARCHAR2(2 CHAR),
    acti VARCHAR2(12 CHAR),
    prst VARCHAR2(12 CHAR),
    refot VARCHAR2(64 CHAR),
    trjt VARCHAR2(12 CHAR),
    trjtc VARCHAR2(10 CHAR),
    clecome NUMBER(9),
    dtce1 DATE,
    clecomd NUMBER(9),
    dtcd1 DATE,
    ean VARCHAR2(18 CHAR),
    lib VARCHAR2(100 CHAR),
    libqte VARCHAR2(20 CHAR),
    socf VARCHAR2(10 CHAR),
    clt VARCHAR2(10 CHAR),
    recep VARCHAR2(64 CHAR),
    scontrat VARCHAR2(4 CHAR),
    agenu VARCHAR2(8 CHAR),
    colis VARCHAR2(1 CHAR),
    crt NUMBER(1),
    nbchg2 NUMBER(2),
    nbliv2 NUMBER(2),
    cldv NUMBER(9),
    dtsup DATE,
    hsup NUMBER(17,9),
    agensup VARCHAR2(8 CHAR),
    id_mtfa NUMBER(9),
    refomp VARCHAR2(128 CHAR),
    CONSTRAINT otsu_pk PRIMARY KEY (ortr)
);

CREATE TABLE ottp (
    ottp NUMBER(9) NOT NULL,
    ortr NUMBER(9),
    ot NUMBER(9),
    voya NUMBER(9),
    etatv VARCHAR2(1 CHAR),
    kms NUMBER(5),
    tps NUMBER(17,9),
    seqce NUMBER(9),
    seqcd NUMBER(9),
    parc VARCHAR2(5 CHAR),
    etatbo NUMBER(9),
    tipf VARCHAR2(12 CHAR),
    mmex VARCHAR2(12 CHAR),
    ext VARCHAR2(8 CHAR),
    trac VARCHAR2(8 CHAR),
    remq VARCHAR2(8 CHAR),
    cond1 VARCHAR2(8 CHAR),
    cond2 VARCHAR2(8 CHAR),
    equi VARCHAR2(4 CHAR),
    affrete VARCHAR2(10 CHAR),
    tafe NUMBER(9),
    envp VARCHAR2(12 CHAR),
    typtp NUMBER(1),
    lg NUMBER(2),
    mtvtde NUMBER(17,9),
    mtprv NUMBER(17,9),
    mtre NUMBER(17,9),
    mtrfa NUMBER(17,9),
    mttr NUMBER(17,9),
    mttrh NUMBER(17,9),
    mttra NUMBER(17,9),
    mtnet NUMBER(17,9),
    mtacde NUMBER(17,9),
    mttraf NUMBER(17,9),
    mtactr NUMBER(17,9),
    etatca VARCHAR2(1 CHAR),
    dtr1 DATE,
    dtr2 DATE,
    ve VARCHAR2(26 CHAR),
    vd VARCHAR2(26 CHAR),
    zecoe VARCHAR2(5 CHAR),
    zecod VARCHAR2(5 CHAR),
    rege VARCHAR2(5 CHAR),
    regd VARCHAR2(5 CHAR),
    cpe VARCHAR2(7 CHAR),
    cpd VARCHAR2(7 CHAR),
    clt VARCHAR2(10 CHAR),
    tarif VARCHAR2(8 CHAR),
    mtafp NUMBER(17,9),
    excluca NUMBER(1),
    ottpr NUMBER(9),
    ref_ottp VARCHAR2(64 CHAR),
    ref_voya VARCHAR2(15 CHAR),
    kmstp NUMBER(6),
    chkmanut NUMBER(1),
    chkcaman NUMBER(1),
    coeffcaman NUMBER(12,9),
    agce VARCHAR2(10 CHAR),
    co2_prev NUMBER(6),
    co2_calc NUMBER(6),
    co2_reel NUMBER(6),
    peage_prev NUMBER(6,2),
    peage_calc NUMBER(6,2),
    peage_reel NUMBER(6,2),
    ecotaxe_prev NUMBER(6,2),
    ecotaxe_calc NUMBER(6,2),
    ecotaxe_reel NUMBER(6,2),
    lstv_statut_ottp NUMBER(9),
    ottp_kms NUMBER(9),
    id_gedmouv VARCHAR2(64 CHAR),
    CONSTRAINT ottp_pk PRIMARY KEY (ottp)
);

CREATE TABLE pays (
    pays NUMBER(3) NOT NULL,
    lib VARCHAR2(25 CHAR),
    abrg VARCHAR2(3 CHAR),
    fm0_pay VARCHAR2(3 CHAR),
    fm1_pay VARCHAR2(3 CHAR),
    tn_pays_number NUMBER(3),
    pays_ta VARCHAR2(3 CHAR),
    iso3166_alpha2 VARCHAR2(2 CHAR),
    CONSTRAINT pays_pk PRIMARY KEY (pays)
);

CREATE TABLE prod (
    ean VARCHAR2(18 CHAR) NOT NULL,
    design VARCHAR2(100 CHAR),
    fm0_apr VARCHAR2(3 CHAR),
    fm1_apr VARCHAR2(3 CHAR),
    fm0_tpt VARCHAR2(3 CHAR),
    fm1_tpt VARCHAR2(3 CHAR),
    fm0_spt VARCHAR2(3 CHAR),
    fm1_spt VARCHAR2(3 CHAR),
    arnd VARCHAR2(2 CHAR),
    emba VARCHAR2(6 CHAR),
    poidsm NUMBER(17,9),
    volm NUMBER(17,9),
    longm NUMBER(17,9),
    largm NUMBER(17,9),
    hautm NUMBER(17,9),
    fabric VARCHAR2(30 CHAR),
    dtapp DATE,
    motcle VARCHAR2(12 CHAR),
    ean2 VARCHAR2(13 CHAR),
    unite VARCHAR2(2 CHAR),
    colis VARCHAR2(1 CHAR),
    utpr VARCHAR2(1 CHAR),
    danger VARCHAR2(1 CHAR),
    dgonu VARCHAR2(4 CHAR),
    dgclasse VARCHAR2(4 CHAR),
    dgenum VARCHAR2(15 CHAR),
    dgindice VARCHAR2(5 CHAR),
    car01 VARCHAR2(1 CHAR),
    car02 VARCHAR2(1 CHAR),
    car03 VARCHAR2(1 CHAR),
    car04 VARCHAR2(1 CHAR),
    car05 VARCHAR2(1 CHAR),
    car06 VARCHAR2(1 CHAR),
    car07 VARCHAR2(1 CHAR),
    car08 VARCHAR2(1 CHAR),
    car09 VARCHAR2(1 CHAR),
    car10 VARCHAR2(1 CHAR),
    car11 VARCHAR2(1 CHAR),
    car12 VARCHAR2(1 CHAR),
    car13 VARCHAR2(1 CHAR),
    car14 VARCHAR2(1 CHAR),
    car15 VARCHAR2(1 CHAR),
    car16 VARCHAR2(1 CHAR),
    secable VARCHAR2(1 CHAR),
    typ2_pal VARCHAR2(2 CHAR),
    unpal NUMBER(7,2),
    couleur NUMBER(12),
    utile VARCHAR2(1 CHAR),
    cod_grprod VARCHAR2(13 CHAR),
    ademeach VARCHAR2(10 CHAR),
    ademeachdesc VARCHAR2(2000 CHAR),
    ademevte VARCHAR2(10 CHAR),
    ademevtedesc VARCHAR2(2000 CHAR),
    ewccode VARCHAR2(8 CHAR),
    conv_bale VARCHAR2(64 CHAR),
    ocde VARCHAR2(8 CHAR),
    is_trash NUMBER(1),
    bsd VARCHAR2(1 CHAR),
    design_dechet VARCHAR2(128 CHAR),
    consist_dechet VARCHAR2(1 CHAR),
    contraintes VARCHAR2(64 CHAR),
    idtf VARCHAR2(32 CHAR),
    generer_cbarre VARCHAR2(1 CHAR),
    lavage_necessaire NUMBER(1) NOT NULL,
    ordre_affichage NUMBER(4),
    qtedef NUMBER(17,9),
    cat_technique VARCHAR2(12 CHAR),
    CONSTRAINT prod_pk PRIMARY KEY (ean)
);

CREATE TABLE prst (
    prst VARCHAR2(12 CHAR) NOT NULL,
    lib VARCHAR2(25 CHAR),
    fm0_apt VARCHAR2(3 CHAR),
    fm1_apt VARCHAR2(3 CHAR),
    ean VARCHAR2(18 CHAR),
    acti VARCHAR2(12 CHAR),
    libt1 VARCHAR2(75 CHAR),
    libt2 VARCHAR2(75 CHAR),
    mmex VARCHAR2(12 CHAR),
    equi VARCHAR2(4 CHAR),
    fm0_trf VARCHAR2(3 CHAR),
    fm1_trf VARCHAR2(3 CHAR),
    utile VARCHAR2(1 CHAR),
    CONSTRAINT prst_pk PRIMARY KEY (prst)
);

CREATE TABLE pste (
    soc VARCHAR2(10 CHAR) NOT NULL,
    pref VARCHAR2(3 CHAR) NOT NULL,
    motcle VARCHAR2(12 CHAR) NOT NULL,
    valeur1 NUMBER(17,9),
    valeur2 NUMBER(17,9),
    CONSTRAINT pste_pk PRIMARY KEY (soc, pref, motcle)
);

CREATE TABLE qtes (
    seqc NUMBER(9) NOT NULL,
    unite VARCHAR2(2 CHAR) NOT NULL,
    ot NUMBER(9),
    ottp NUMBER(9),
    otap NUMBER(9),
    qtecde NUMBER(17,9),
    qtep NUMBER(17,9),
    qtec NUMBER(17,9),
    qtel NUMBER(17,9),
    qtet NUMBER(17,9),
    etatr VARCHAR2(1 CHAR),
    etatc VARCHAR2(1 CHAR),
    otp NUMBER(9),
    ots NUMBER(9),
    CONSTRAINT qtes_pk PRIMARY KEY (seqc, unite)
);

CREATE TABLE r119 (
    code NUMBER(2) NOT NULL,
    libelle VARCHAR2(12 CHAR),
    icg VARCHAR2(16 CHAR),
    taux NUMBER(17,9),
    icgach VARCHAR2(16 CHAR),
    dtdeb DATE,
    icg2 VARCHAR2(16 CHAR),
    taux2 NUMBER(17,9),
    icgach2 VARCHAR2(16 CHAR),
    dtdeb2 DATE,
    taux1 NUMBER(5,2),
    taux3 NUMBER(5,2),
    icgach_immo VARCHAR2(9 CHAR),
    icgach2_immo VARCHAR2(9 CHAR),
    autoliquidation_taux NUMBER(17,9),
    autoliquidation_icg VARCHAR2(16 CHAR),
    autoliquidation_icgach VARCHAR2(16 CHAR),
    note CLOB,
    fe_cadre_facturation VARCHAR2(2 CHAR),
    fe_categorie_tva VARCHAR2(2 CHAR),
    fe_vatex_exemption_code VARCHAR2(30 CHAR),
    exigibilite VARCHAR2(1 CHAR) NOT NULL,
    CONSTRAINT r119_pk PRIMARY KEY (code)
);

CREATE TABLE remq (
    remq VARCHAR2(8 CHAR) NOT NULL,
    motcle VARCHAR2(12 CHAR),
    fm0_sre VARCHAR2(3 CHAR),
    fm1_sre VARCHAR2(3 CHAR),
    fm0_rem VARCHAR2(3 CHAR),
    fm1_rem VARCHAR2(3 CHAR),
    fm2_rem VARCHAR2(3 CHAR),
    typc_veh VARCHAR2(2 CHAR),
    dtdeb DATE,
    dtfin DATE,
    socpro VARCHAR2(10 CHAR),
    socuti VARCHAR2(10 CHAR),
    dtcir DATE,
    immaw VARCHAR2(12 CHAR),
    dtimma DATE,
    genre VARCHAR2(32 CHAR),
    marque VARCHAR2(32 CHAR),
    tp VARCHAR2(50 CHAR),
    serie VARCHAR2(32 CHAR),
    caros VARCHAR2(32 CHAR),
    energie VARCHAR2(3 CHAR),
    puisfic VARCHAR2(3 CHAR),
    plassi VARCHAR2(3 CHAR),
    largext NUMBER(17,9),
    longext NUMBER(17,9),
    hautext NUMBER(17,9),
    surf NUMBER(17,9),
    ptc NUMBER(17,9),
    pv NUMBER(17,9),
    ptr NUMBER(17,9),
    dbav NUMBER(3),
    trmn NUMBER(5),
    prefec VARCHAR2(20 CHAR),
    refcg VARCHAR2(25 CHAR),
    dtdom DATE,
    dtcertif DATE,
    certif VARCHAR2(12 CHAR),
    taxreg NUMBER(17,9),
    taxpara NUMBER(17,9),
    codecg VARCHAR2(12 CHAR),
    numcg VARCHAR2(13 CHAR),
    largint NUMBER(17,9),
    longint NUMBER(17,9),
    hautint NUMBER(17,9),
    nbess NUMBER(2),
    dimpneu VARCHAR2(18 CHAR),
    cntce NUMBER(17,9),
    unite VARCHAR2(2 CHAR),
    marquec VARCHAR2(15 CHAR),
    nbpal NUMBER(4),
    emba VARCHAR2(6 CHAR),
    nbemba NUMBER(3),
    fm0_age VARCHAR2(3 CHAR),
    fm1_age VARCHAR2(3 CHAR),
    cond VARCHAR2(8 CHAR),
    cond2 VARCHAR2(8 CHAR),
    equi VARCHAR2(4 CHAR),
    fm0_tra VARCHAR2(3 CHAR),
    fm1_tra VARCHAR2(3 CHAR),
    fm2_tra VARCHAR2(3 CHAR),
    trac VARCHAR2(8 CHAR),
    coutklo NUMBER(17,9),
    coutjlo NUMBER(17,9),
    coutslo NUMBER(17,9),
    coutmlo NUMBER(17,9),
    neuf VARCHAR2(1 CHAR),
    credit VARCHAR2(1 CHAR),
    duree NUMBER(17,9),
    frns VARCHAR2(8 CHAR),
    pxach NUMBER(17,9),
    pxpneu NUMBER(17,9),
    mtfin NUMBER(17,9),
    typfin VARCHAR2(12 CHAR),
    valvte NUMBER(17,9),
    coutfin NUMBER(17,9),
    coutdep NUMBER(17,9),
    coutass NUMBER(17,9),
    coutvg NUMBER(17,9),
    coutken NUMBER(17,9),
    coutkpn NUMBER(17,9),
    coutk NUMBER(17,9),
    coutj NUMBER(17,9),
    couth NUMBER(17,9),
    dtetude DATE,
    valbilan NUMBER(17,9),
    valneg NUMBER(17,9),
    clt VARCHAR2(10 CHAR),
    dtvte DATE,
    pxvte NUMBER(17,9),
    refvte VARCHAR2(12 CHAR),
    parc VARCHAR2(5 CHAR),
    socf VARCHAR2(10 CHAR),
    socas VARCHAR2(10 CHAR),
    socfin VARCHAR2(10 CHAR),
    gage VARCHAR2(1 CHAR),
    cuve VARCHAR2(12 CHAR),
    utile VARCHAR2(1 CHAR),
    fm0_cvo VARCHAR2(3 CHAR),
    fm1_cvo VARCHAR2(3 CHAR),
    catv VARCHAR2(12 CHAR),
    typc_mut VARCHAR2(2 CHAR),
    mobilite NUMBER(3),
    ptlgg VARCHAR2(10 CHAR),
    cltptg VARCHAR2(10 CHAR),
    flotte VARCHAR2(1 CHAR),
    citerneid VARCHAR2(8 CHAR),
    clts_atl VARCHAR2(10 CHAR),
    fma_veh VARCHAR2(4 CHAR),
    notes_atl VARCHAR2(2000 CHAR),
    dtor DATE,
    kmsor NUMBER(9),
    financeduree NUMBER(9,2),
    financedate DATE,
    financemensual NUMBER(9,2),
    cg_d21_cnit VARCHAR2(32 CHAR),
    cg_d3_nomcommerc VARCHAR2(32 CHAR),
    cg_f1_ptcta NUMBER(9,2),
    cg_g_pts NUMBER(9,2),
    cg_j_categoriece VARCHAR2(32 CHAR),
    cg_j2_carosce VARCHAR2(32 CHAR),
    cg_k_numrecep VARCHAR2(32 CHAR),
    cg_p1_cylindree NUMBER(9,2),
    cg_s2_pldebout NUMBER(3),
    cg_v7_co2 NUMBER(9,2),
    cg_v9_classe_env VARCHAR2(32 CHAR),
    cg_h_dtdebvalcg DATE,
    cg_h_dtfinvalcg DATE,
    cg_x1_dtvisite DATE,
    cg_y3_taxc02 NUMBER(9,2),
    cg_y4_taxgescertif NUMBER(9,2),
    cg_y5_taxachemcertif NUMBER(9,2),
    cg_y6_taxtotal NUMBER(9,2),
    cg_z1_mentionspe VARCHAR2(64 CHAR),
    cg_z2_mentionspe VARCHAR2(64 CHAR),
    cg_z3_mentionspe VARCHAR2(64 CHAR),
    cg_z4_mentionspe VARCHAR2(64 CHAR),
    soc_horsparc VARCHAR2(10 CHAR),
    horsparc VARCHAR2(1 CHAR) NOT NULL,
    finance_type NUMBER(1),
    finance_seuilkms NUMBER(7),
    finance_amort_type NUMBER(1),
    finance_amort_duree NUMBER(2),
    finance_init_kms NUMBER(7),
    finance_init_nbloyers NUMBER(2),
    finance_init_loyers NUMBER(9,2),
    finance_jours_prod NUMBER(3),
    finance_kms_jour NUMBER(4),
    lstv_parc_typevehl NUMBER(9),
    suspension NUMBER(1) NOT NULL,
    finance_echu NUMBER(1),
    valvte_type NUMBER(1),
    finance_surcoutkm NUMBER(9,3),
    remq2 VARCHAR2(8 CHAR),
    finance_txassu NUMBER(6,3),
    finance_txinteret NUMBER(6,3),
    hrsor NUMBER(9),
    valvte_date DATE,
    cath VARCHAR2(13 CHAR),
    CONSTRAINT remq_pk PRIMARY KEY (remq)
);

CREATE TABLE sccm (
    soc VARCHAR2(10 CHAR) NOT NULL,
    dtdeb DATE NOT NULL,
    dtfin DATE,
    refcontrat VARCHAR2(64 CHAR),
    CONSTRAINT sccm_pk PRIMARY KEY (soc, dtdeb)
);

CREATE TABLE scte (
    soc VARCHAR2(10 CHAR) NOT NULL,
    societe VARCHAR2(12 CHAR),
    ens1 VARCHAR2(40 CHAR),
    ens2 VARCHAR2(40 CHAR),
    ens3 VARCHAR2(40 CHAR),
    adr1 VARCHAR2(40 CHAR),
    adr2 VARCHAR2(40 CHAR),
    adr3 VARCHAR2(40 CHAR),
    ville VARCHAR2(26 CHAR),
    cp VARCHAR2(7 CHAR),
    pays NUMBER(3),
    region VARCHAR2(5 CHAR),
    zgeo VARCHAR2(5 CHAR),
    clecom NUMBER(9),
    telph VARCHAR2(21 CHAR),
    telint VARCHAR2(4 CHAR),
    telec VARCHAR2(21 CHAR),
    telex VARCHAR2(10 CHAR),
    journal VARCHAR2(3 CHAR),
    devise VARCHAR2(3 CHAR),
    jurid VARCHAR2(32 CHAR),
    capital NUMBER(22,2),
    regcom VARCHAR2(32 CHAR),
    siret VARCHAR2(25 CHAR),
    ape VARCHAR2(20 CHAR),
    agce VARCHAR2(4 CHAR),
    srve VARCHAR2(4 CHAR),
    exp VARCHAR2(4 CHAR),
    nomexp VARCHAR2(20 CHAR),
    telexp VARCHAR2(21 CHAR),
    posexp VARCHAR2(4 CHAR),
    tcpexp VARCHAR2(11 CHAR),
    parc VARCHAR2(5 CHAR),
    socf VARCHAR2(10 CHAR),
    fm0_dmp VARCHAR2(3 CHAR),
    fm1_dmp VARCHAR2(3 CHAR),
    fm0_tsp VARCHAR2(3 CHAR),
    fm1_tsp VARCHAR2(3 CHAR),
    fm0_ent VARCHAR2(3 CHAR),
    fm1_ent VARCHAR2(3 CHAR),
    typc_pfa VARCHAR2(2 CHAR),
    div NUMBER(2),
    typc_soc VARCHAR2(2 CHAR),
    trac VARCHAR2(8 CHAR),
    remq VARCHAR2(8 CHAR),
    icg VARCHAR2(16 CHAR),
    modrgt NUMBER(2),
    delrgt NUMBER(6),
    codeban VARCHAR2(5 CHAR),
    codegui VARCHAR2(5 CHAR),
    numcompte VARCHAR2(11 CHAR),
    clerib VARCHAR2(2 CHAR),
    agence VARCHAR2(24 CHAR),
    intit VARCHAR2(24 CHAR),
    telphb VARCHAR2(21 CHAR),
    dtapp DATE,
    tarif VARCHAR2(8 CHAR),
    contrat VARCHAR2(12 CHAR),
    licence VARCHAR2(12 CHAR),
    typlice VARCHAR2(12 CHAR),
    comexp VARCHAR2(75 CHAR),
    comcpt VARCHAR2(75 CHAR),
    typc_cfm VARCHAR2(2 CHAR),
    cpte VARCHAR2(16 CHAR),
    typrgt NUMBER(3),
    compta VARCHAR2(1 CHAR),
    nii VARCHAR2(15 CHAR),
    cedex VARCHAR2(26 CHAR),
    icrnf NUMBER(1),
    icrnf1 VARCHAR2(32 CHAR),
    icrnf2 VARCHAR2(32 CHAR),
    telcod NUMBER(6),
    typ2_aap VARCHAR2(2 CHAR),
    artr VARCHAR2(3 CHAR),
    dtaap DATE,
    affrete VARCHAR2(10 CHAR),
    cond VARCHAR2(8 CHAR),
    dtdisp DATE,
    mmex VARCHAR2(12 CHAR),
    etatmsga NUMBER(1),
    licence2 VARCHAR2(13 CHAR),
    facman VARCHAR2(6 CHAR),
    genman VARCHAR2(6 CHAR),
    vftrf VARCHAR2(1 CHAR),
    dttrf DATE,
    frnt VARCHAR2(10 CHAR),
    ss VARCHAR2(15 CHAR),
    mmexr VARCHAR2(12 CHAR),
    mtstat1 NUMBER(17,9),
    mtstat2 NUMBER(17,9),
    anmois1 VARCHAR2(6 CHAR),
    anmois2 VARCHAR2(6 CHAR),
    sustax VARCHAR2(1 CHAR),
    arnd VARCHAR2(2 CHAR),
    frup NUMBER(1),
    utile VARCHAR2(1 CHAR),
    rptfac NUMBER(3),
    rgt_soc VARCHAR2(10 CHAR),
    nbvoy NUMBER(6),
    jalach VARCHAR2(3 CHAR),
    ptlgg VARCHAR2(10 CHAR),
    cltptg VARCHAR2(10 CHAR),
    chktarifphase NUMBER(1),
    chkvlphase NUMBER(1),
    nic VARCHAR2(5 CHAR),
    siren VARCHAR2(20 CHAR),
    vl1 VARCHAR2(4 CHAR),
    reportlist NUMBER(9),
    dbrup NUMBER(4),
    fac_rup_aff VARCHAR2(64 CHAR),
    fac_rup_deb VARCHAR2(64 CHAR),
    is_hold_by_trigger NUMBER(1),
    danger_recep VARCHAR2(32 CHAR),
    danger_valid DATE,
    danger_dpt VARCHAR2(3 CHAR),
    socrec VARCHAR2(10 CHAR),
    fm0_scl VARCHAR2(3 CHAR),
    fm1_scl VARCHAR2(3 CHAR),
    iban VARCHAR2(34 CHAR),
    bic VARCHAR2(11 CHAR),
    nfmandat NUMBER(9),
    langue VARCHAR2(3 CHAR),
    vl2 VARCHAR2(4 CHAR),
    chkmoyen VARCHAR2(8 CHAR),
    wfprixaff NUMBER(1) NOT NULL,
    lcpf VARCHAR2(5 CHAR),
    qualite NUMBER(2),
    note_gedtrans VARCHAR2(32 CHAR),
    sinari_id VARCHAR2(16 CHAR),
    sinari_utile VARCHAR2(1 CHAR),
    id_prefixe1 NUMBER(2),
    id_prefixe2 NUMBER(2),
    fe_adresse VARCHAR2(125 CHAR),
    fe_type_adresse VARCHAR2(4 CHAR),
    fe_type_adresse_achat VARCHAR2(4 CHAR),
    fe_adresse_achat VARCHAR2(125 CHAR),
    CONSTRAINT scte_pk PRIMARY KEY (soc)
);

CREATE TABLE seqc (
    seqc NUMBER(9) NOT NULL,
    ot NUMBER(9),
    otp NUMBER(9),
    ottp NUMBER(9),
    ots NUMBER(9),
    otap NUMBER(9),
    lgp NUMBER(3),
    lgs NUMBER(3),
    lgtp NUMBER(4),
    lgv NUMBER(4),
    soc VARCHAR2(10 CHAR),
    ptlg VARCHAR2(10 CHAR),
    cltpt VARCHAR2(10 CHAR),
    cp VARCHAR2(7 CHAR),
    ville VARCHAR2(26 CHAR),
    clecom NUMBER(9),
    pays NUMBER(3),
    region VARCHAR2(5 CHAR),
    actv VARCHAR2(3 CHAR),
    ens1 VARCHAR2(40 CHAR),
    dtc1 DATE,
    hc1 NUMBER(17,9),
    dtc2 DATE,
    hc2 NUMBER(17,9),
    dtr1 DATE,
    hr1 NUMBER(17,9),
    dtr2 DATE,
    hr2 NUMBER(17,9),
    dtp DATE,
    hp NUMBER(17,9),
    typc_nch VARCHAR2(2 CHAR),
    tpsat NUMBER(17,9),
    tpsac NUMBER(17,9),
    etatc VARCHAR2(1 CHAR),
    kcpt NUMBER(7),
    alre VARCHAR2(1 CHAR),
    voya NUMBER(9),
    libqter VARCHAR2(20 CHAR),
    zeco VARCHAR2(5 CHAR),
    zgeo VARCHAR2(5 CHAR),
    etatv VARCHAR2(1 CHAR),
    rdv VARCHAR2(15 CHAR),
    ztax VARCHAR2(5 CHAR),
    libqte VARCHAR2(20 CHAR),
    titrepf VARCHAR2(12 CHAR),
    seqcpes NUMBER(9),
    ean VARCHAR2(18 CHAR),
    bonpes VARCHAR2(64 CHAR),
    fm0_ben VARCHAR2(8 CHAR),
    fm0_ben2 VARCHAR2(8 CHAR),
    kcpt2 NUMBER(7),
    adr1 VARCHAR2(40 CHAR),
    tpsd NUMBER(17,9),
    etatbenne NUMBER(1),
    etatps NUMBER(1),
    etatltg NUMBER(1),
    libqted VARCHAR2(30 CHAR),
    seqcr NUMBER(9),
    zone_id NUMBER(9),
    echpal VARCHAR2(1 CHAR),
    contact VARCHAR2(64 CHAR),
    ref1 VARCHAR2(64 CHAR),
    ref2 VARCHAR2(64 CHAR),
    nomc VARCHAR2(64 CHAR),
    refusc VARCHAR2(1 CHAR),
    nomr VARCHAR2(64 CHAR),
    refusr VARCHAR2(1 CHAR),
    mailr VARCHAR2(64 CHAR),
    groupe NUMBER(9),
    datebutoir DATE,
    chkdtplanning NUMBER(1),
    seqc_kms NUMBER(9),
    codesecret VARCHAR2(64 CHAR),
    etat_validation_qte_reelle VARCHAR2(1 CHAR),
    fuseau VARCHAR2(12 CHAR),
    CONSTRAINT seqc_pk PRIMARY KEY (seqc)
);

CREATE TABLE tafd (
    voya NUMBER(9) NOT NULL,
    tafe NUMBER(9) NOT NULL,
    tafd NUMBER(9) NOT NULL,
    frnt VARCHAR2(10 CHAR),
    lg NUMBER(3),
    fm0_frt VARCHAR2(3 CHAR),
    fm1_frt VARCHAR2(3 CHAR),
    natlg VARCHAR2(1 CHAR),
    edite VARCHAR2(1 CHAR),
    reel VARCHAR2(1 CHAR),
    qte NUMBER(17,9),
    pu NUMBER(17,9),
    mtht NUMBER(13,2),
    mtach NUMBER(13,2),
    cdtva NUMBER(2),
    unite VARCHAR2(2 CHAR),
    icg VARCHAR2(16 CHAR),
    tarif VARCHAR2(8 CHAR),
    lib VARCHAR2(75 CHAR),
    trifac VARCHAR2(40 CHAR),
    dtacts DATE,
    etatc VARCHAR2(1 CHAR),
    devise VARCHAR2(3 CHAR),
    fixing NUMBER(17,9),
    sustax VARCHAR2(1 CHAR),
    cons NUMBER(9),
    etatcum VARCHAR2(1 CHAR),
    ottp NUMBER(9),
    etatm VARCHAR2(1 CHAR),
    etatp VARCHAR2(1 CHAR),
    ica VARCHAR2(16 CHAR),
    icgges VARCHAR2(16 CHAR),
    etaticg NUMBER(1),
    chktaxephase NUMBER(1),
    txrem NUMBER(17,9),
    mtbaserem NUMBER(17,9),
    CONSTRAINT tafd_pk PRIMARY KEY (voya, tafe, tafd)
);

CREATE TABLE tafe (
    tafe NUMBER(9) NOT NULL,
    cnut NUMBER(3),
    ptri VARCHAR2(5 CHAR),
    affrete VARCHAR2(10 CHAR),
    fac NUMBER(10),
    prup VARCHAR2(5 CHAR),
    modrgt NUMBER(2),
    delrgt NUMBER(6),
    dtfct DATE,
    dtprf DATE,
    pfet VARCHAR2(8 CHAR),
    socf VARCHAR2(10 CHAR),
    pltp VARCHAR2(5 CHAR),
    etat VARCHAR2(1 CHAR),
    obsfc VARCHAR2(75 CHAR),
    txcd NUMBER(3),
    mtnet NUMBER(13,2),
    etatv VARCHAR2(1 CHAR),
    etatm VARCHAR2(1 CHAR),
    mtttc NUMBER(13,2),
    lotedt NUMBER(9),
    lpaj VARCHAR2(5 CHAR),
    nbvoy NUMBER(6),
    dvfct VARCHAR2(3 CHAR),
    dvsct VARCHAR2(3 CHAR),
    fxfct NUMBER(17,9),
    fxsct NUMBER(17,9),
    mtexo NUMBER(13,2),
    mttva NUMBER(13,2),
    mtstax NUMBER(13,2),
    rcpfa VARCHAR2(8 CHAR),
    vftrf VARCHAR2(1 CHAR),
    dttrf DATE,
    encais VARCHAR2(1 CHAR),
    icg VARCHAR2(16 CHAR),
    rgt_afrt VARCHAR2(10 CHAR),
    facafrt VARCHAR2(255 CHAR),
    ismandate NUMBER(1),
    commentaire CLOB,
    bon_a_payer NUMBER(1),
    lstv_bapafrt NUMBER,
    trf_bon_a_payer NUMBER(1),
    dttrf_bon_a_payer DATE,
    commentaire_bap CLOB,
    fe_cadre_facturation VARCHAR2(2 CHAR),
    fe_adresse_vendeur VARCHAR2(125 CHAR),
    fe_adresse_acheteur VARCHAR2(125 CHAR),
    fe_adresse_regle_a VARCHAR2(125 CHAR),
    invoice_id VARCHAR2(36 CHAR),
    fe_type_facture VARCHAR2(3 CHAR),
    fe_ref_acheteur VARCHAR2(100 CHAR),
    fe_type_adresse_vendeur VARCHAR2(4 CHAR),
    fe_type_adresse_acheteur VARCHAR2(4 CHAR),
    fe_type_adresse_regle_a VARCHAR2(4 CHAR),
    fe_exigibilite_tva VARCHAR2(3 CHAR),
    technical_status VARCHAR2(30 CHAR),
    code_statut_technique NUMBER,
    CONSTRAINT tafe_pk PRIMARY KEY (tafe)
);

CREATE TABLE taxd (
    ortr NUMBER(9) NOT NULL,
    taxe NUMBER(9) NOT NULL,
    taxd NUMBER(9) NOT NULL,
    frnt VARCHAR2(10 CHAR),
    ot NUMBER(9),
    lg NUMBER(3),
    lg2 NUMBER(3),
    fm0_frt VARCHAR2(3 CHAR),
    fm1_frt VARCHAR2(3 CHAR),
    gene VARCHAR2(5 CHAR),
    natlg VARCHAR2(1 CHAR),
    afac VARCHAR2(1 CHAR),
    edite VARCHAR2(1 CHAR),
    reel VARCHAR2(1 CHAR),
    gere VARCHAR2(1 CHAR),
    asml VARCHAR2(1 CHAR),
    qte NUMBER(17,9),
    pu NUMBER(17,9),
    mtht NUMBER(13,2),
    mtach NUMBER(13,2),
    cdtva NUMBER(2),
    unite VARCHAR2(2 CHAR),
    icg VARCHAR2(16 CHAR),
    ica VARCHAR2(16 CHAR),
    tarif VARCHAR2(8 CHAR),
    lib VARCHAR2(75 CHAR),
    fac NUMBER(10),
    trifac VARCHAR2(40 CHAR),
    typc_ncu VARCHAR2(2 CHAR),
    nivcum NUMBER(1),
    nivord NUMBER(2),
    otge NUMBER(9),
    gene_nto VARCHAR2(2 CHAR),
    dtacts DATE,
    etatc VARCHAR2(1 CHAR),
    devise VARCHAR2(3 CHAR),
    fixing NUMBER(17,9),
    sustax VARCHAR2(1 CHAR),
    encais VARCHAR2(1 CHAR),
    purup VARCHAR2(1 CHAR),
    icgges VARCHAR2(16 CHAR),
    etaticg NUMBER(1),
    taxe_from NUMBER(9),
    taxeg NUMBER(9),
    txrem NUMBER(17,9),
    mtbaserem NUMBER(17,9),
    CONSTRAINT taxd_pk PRIMARY KEY (ortr, taxe, taxd)
);

CREATE TABLE taxe (
    taxe NUMBER(9) NOT NULL,
    cnut NUMBER(3),
    ptri VARCHAR2(5 CHAR),
    clt VARCHAR2(10 CHAR),
    fac NUMBER(10),
    prup VARCHAR2(5 CHAR),
    modrgt NUMBER(2),
    delrgt NUMBER(6),
    dtfct DATE,
    dtprf DATE,
    pfet VARCHAR2(8 CHAR),
    socf VARCHAR2(10 CHAR),
    pltp VARCHAR2(5 CHAR),
    etat VARCHAR2(1 CHAR),
    obsfc VARCHAR2(75 CHAR),
    txcd NUMBER(3),
    mtnet NUMBER(13,2),
    etatv VARCHAR2(1 CHAR),
    etatm VARCHAR2(1 CHAR),
    mtttc NUMBER(13,2),
    lotedt NUMBER(9),
    lpaj VARCHAR2(5 CHAR),
    nbrot NUMBER(6),
    dvfct VARCHAR2(3 CHAR),
    dvsct VARCHAR2(3 CHAR),
    fxfct NUMBER(17,9),
    fxsct NUMBER(17,9),
    mtexo NUMBER(13,2),
    mttva NUMBER(13,2),
    mtstax NUMBER(13,2),
    fac_clt VARCHAR2(10 CHAR),
    rgt_clt VARCHAR2(10 CHAR),
    rcpfa VARCHAR2(8 CHAR),
    vftrf VARCHAR2(1 CHAR),
    dttrf DATE,
    acti VARCHAR2(12 CHAR),
    encais VARCHAR2(1 CHAR),
    icg VARCHAR2(16 CHAR),
    cldv NUMBER(9),
    dtenv DATE,
    typtp NUMBER(1),
    issplit NUMBER(1),
    ismandate NUMBER(1),
    commentaire CLOB,
    id_prefixe NUMBER(2),
    fe_cadre_facturation VARCHAR2(2 CHAR),
    fe_adresse_vendeur VARCHAR2(125 CHAR),
    fe_adresse_acheteur VARCHAR2(125 CHAR),
    fe_adresse_payeur VARCHAR2(125 CHAR),
    fe_adresse_facture VARCHAR2(125 CHAR),
    invoice_id VARCHAR2(36 CHAR),
    fe_type_facture VARCHAR2(3 CHAR),
    fe_ref_acheteur VARCHAR2(100 CHAR),
    fe_type_adresse_vendeur VARCHAR2(4 CHAR),
    fe_type_adresse_acheteur VARCHAR2(4 CHAR),
    fe_type_adresse_payeur VARCHAR2(4 CHAR),
    fe_type_adresse_facture VARCHAR2(4 CHAR),
    fe_exigibilite_tva VARCHAR2(3 CHAR),
    socrec VARCHAR2(10 CHAR),
    technical_status VARCHAR2(30 CHAR),
    code_statut_technique NUMBER(3),
    avoir NUMBER(9),
    CONSTRAINT taxe_pk PRIMARY KEY (taxe)
);

CREATE TABLE titr (
    titr VARCHAR2(12 CHAR) NOT NULL,
    lib VARCHAR2(75 CHAR),
    CONSTRAINT titr_pk PRIMARY KEY (titr)
);

CREATE TABLE trac (
    trac VARCHAR2(8 CHAR) NOT NULL,
    motcle VARCHAR2(12 CHAR),
    fm0_str VARCHAR2(3 CHAR),
    fm1_str VARCHAR2(3 CHAR),
    fm0_tra VARCHAR2(3 CHAR),
    fm1_tra VARCHAR2(3 CHAR),
    fm2_tra VARCHAR2(3 CHAR),
    typc_veh VARCHAR2(2 CHAR),
    dtdeb DATE,
    dtfin DATE,
    socpro VARCHAR2(10 CHAR),
    socuti VARCHAR2(10 CHAR),
    dtcir DATE,
    immaw VARCHAR2(12 CHAR),
    dtimma DATE,
    genre VARCHAR2(32 CHAR),
    marque VARCHAR2(32 CHAR),
    tp VARCHAR2(50 CHAR),
    serie VARCHAR2(32 CHAR),
    caros VARCHAR2(32 CHAR),
    energie VARCHAR2(3 CHAR),
    puisfic VARCHAR2(3 CHAR),
    plassi VARCHAR2(3 CHAR),
    largext NUMBER(17,9),
    longext NUMBER(17,9),
    hautext NUMBER(17,9),
    surf NUMBER(17,9),
    ptc NUMBER(17,9),
    pv NUMBER(17,9),
    ptr NUMBER(17,9),
    dbav NUMBER(3),
    trmn NUMBER(5),
    prefec VARCHAR2(20 CHAR),
    refcg VARCHAR2(25 CHAR),
    dtdom DATE,
    dtcertif DATE,
    certif VARCHAR2(12 CHAR),
    taxreg NUMBER(17,9),
    taxpara NUMBER(17,9),
    codecg VARCHAR2(12 CHAR),
    numcg VARCHAR2(13 CHAR),
    largint NUMBER(17,9),
    longint NUMBER(17,9),
    hautint NUMBER(17,9),
    nbess NUMBER(2),
    dimpneu VARCHAR2(18 CHAR),
    reftach VARCHAR2(20 CHAR),
    refdisc VARCHAR2(20 CHAR),
    cntce NUMBER(17,9),
    unite VARCHAR2(2 CHAR),
    marquec VARCHAR2(15 CHAR),
    nbpal NUMBER(4),
    emba VARCHAR2(6 CHAR),
    nbemba NUMBER(3),
    radtel VARCHAR2(21 CHAR),
    titre VARCHAR2(12 CHAR),
    contratf VARCHAR2(12 CHAR),
    dtdebc DATE,
    dtfinc DATE,
    licence VARCHAR2(12 CHAR),
    typlice VARCHAR2(12 CHAR),
    fm0_age VARCHAR2(3 CHAR),
    fm1_age VARCHAR2(3 CHAR),
    cond VARCHAR2(8 CHAR),
    cond2 VARCHAR2(8 CHAR),
    equi VARCHAR2(4 CHAR),
    fm0_rem VARCHAR2(3 CHAR),
    fm1_rem VARCHAR2(3 CHAR),
    fm2_rem VARCHAR2(3 CHAR),
    remq VARCHAR2(8 CHAR),
    coutklo NUMBER(17,9),
    coutjlo NUMBER(17,9),
    coutslo NUMBER(17,9),
    coutmlo NUMBER(17,9),
    neuf VARCHAR2(1 CHAR),
    credit VARCHAR2(1 CHAR),
    frns VARCHAR2(8 CHAR),
    duree NUMBER(17,9),
    pxach NUMBER(17,9),
    pxpneu NUMBER(17,9),
    mtfin NUMBER(17,9),
    typfin VARCHAR2(12 CHAR),
    valvte NUMBER(17,9),
    coutfin NUMBER(17,9),
    coutdep NUMBER(17,9),
    coutass NUMBER(17,9),
    coutvg NUMBER(17,9),
    coutken NUMBER(17,9),
    coutkpn NUMBER(17,9),
    coutk NUMBER(17,9),
    coutj NUMBER(17,9),
    couth NUMBER(17,9),
    dtetude DATE,
    valbilan NUMBER(17,9),
    valneg NUMBER(17,9),
    clt VARCHAR2(10 CHAR),
    dtvte DATE,
    pxvte NUMBER(17,9),
    refvte VARCHAR2(12 CHAR),
    parc VARCHAR2(5 CHAR),
    socf VARCHAR2(10 CHAR),
    dtdisp DATE,
    chgut NUMBER(17,9),
    socas VARCHAR2(10 CHAR),
    socfin VARCHAR2(10 CHAR),
    gage VARCHAR2(1 CHAR),
    mtstat1 NUMBER(17,9),
    mtstat2 NUMBER(17,9),
    anmois1 VARCHAR2(6 CHAR),
    anmois2 VARCHAR2(6 CHAR),
    utile VARCHAR2(1 CHAR),
    vftrf VARCHAR2(1 CHAR),
    dttrf DATE,
    fm0_cvo VARCHAR2(3 CHAR),
    fm1_cvo VARCHAR2(3 CHAR),
    catv VARCHAR2(12 CHAR),
    typc_mut VARCHAR2(2 CHAR),
    mobilite NUMBER(3),
    ptlgg VARCHAR2(10 CHAR),
    cltptg VARCHAR2(10 CHAR),
    flotte VARCHAR2(1 CHAR),
    citerneid VARCHAR2(8 CHAR),
    df NUMBER(9,3),
    clts_atl VARCHAR2(10 CHAR),
    fma_veh VARCHAR2(4 CHAR),
    notes_atl VARCHAR2(2000 CHAR),
    dtor DATE,
    kmsor NUMBER(9),
    financeduree NUMBER(9,2),
    financedate DATE,
    financemensual NUMBER(9,2),
    code_mapprofil NUMBER(9),
    cg_d21_cnit VARCHAR2(32 CHAR),
    cg_d3_nomcommerc VARCHAR2(32 CHAR),
    cg_f1_ptcta NUMBER(9,2),
    cg_g_pts NUMBER(9,2),
    cg_j_categoriece VARCHAR2(32 CHAR),
    cg_j2_carosce VARCHAR2(32 CHAR),
    cg_k_numrecep VARCHAR2(32 CHAR),
    cg_p1_cylindree NUMBER(9,2),
    cg_s2_pldebout NUMBER(3),
    cg_v7_co2 NUMBER(9,2),
    cg_v9_classe_env VARCHAR2(32 CHAR),
    classe_euro VARCHAR2(32 CHAR),
    cg_h_dtdebvalcg DATE,
    cg_h_dtfinvalcg DATE,
    cg_x1_dtvisite DATE,
    cg_y3_taxc02 NUMBER(9,2),
    cg_y4_taxgescertif NUMBER(9,2),
    cg_y5_taxachemcertif NUMBER(9,2),
    cg_y6_taxtotal NUMBER(9,2),
    conso_eqpm NUMBER(6,3),
    cg_z1_mentionspe VARCHAR2(64 CHAR),
    cg_z2_mentionspe VARCHAR2(64 CHAR),
    cg_z3_mentionspe VARCHAR2(64 CHAR),
    cg_z4_mentionspe VARCHAR2(64 CHAR),
    soc_horsparc VARCHAR2(10 CHAR),
    horsparc VARCHAR2(1 CHAR) NOT NULL,
    finance_type NUMBER(1),
    finance_seuilkms NUMBER(7),
    finance_amort_type NUMBER(1),
    finance_amort_duree NUMBER(2),
    finance_init_kms NUMBER(7),
    finance_init_nbloyers NUMBER(2),
    finance_init_loyers NUMBER(9,2),
    finance_jours_prod NUMBER(3),
    finance_kms_jour NUMBER(4),
    lstv_parc_typevehl NUMBER(9),
    suspension NUMBER(1) NOT NULL,
    finance_echu NUMBER(1),
    valvte_type NUMBER(1),
    finance_surcoutkm NUMBER(9,3),
    remq2 VARCHAR2(8 CHAR),
    finance_txassu NUMBER(6,3),
    finance_txinteret NUMBER(6,3),
    hrsor NUMBER(9),
    valvte_date DATE,
    cg_p2_puissnett NUMBER(9,2),
    cath VARCHAR2(13 CHAR),
    CONSTRAINT trac_pk PRIMARY KEY (trac)
);

CREATE TABLE typc (
    pref VARCHAR2(3 CHAR) NOT NULL,
    typc VARCHAR2(2 CHAR) NOT NULL,
    lib VARCHAR2(25 CHAR),
    img BLOB,
    icon VARCHAR2(64 CHAR),
    icon_color VARCHAR2(32 CHAR),
    CONSTRAINT typc_pk PRIMARY KEY (pref, typc)
);

CREATE TABLE voya (
    kmscnra NUMBER(5),
    national VARCHAR2(1 CHAR),
    voya NUMBER(9) NOT NULL,
    ext VARCHAR2(8 CHAR),
    acti VARCHAR2(12 CHAR),
    typc_voy VARCHAR2(2 CHAR),
    affrete VARCHAR2(10 CHAR),
    trac VARCHAR2(8 CHAR),
    remq VARCHAR2(8 CHAR),
    cond1 VARCHAR2(8 CHAR),
    cond2 VARCHAR2(8 CHAR),
    equi VARCHAR2(4 CHAR),
    dt1 DATE,
    dt2 DATE,
    h1 NUMBER(17,9),
    h2 NUMBER(17,9),
    kcpt1 NUMBER(7),
    kcpt2 NUMBER(7),
    cp1 VARCHAR2(7 CHAR),
    cp2 VARCHAR2(7 CHAR),
    v1 VARCHAR2(26 CHAR),
    v2 VARCHAR2(26 CHAR),
    zeco1 VARCHAR2(5 CHAR),
    zeco2 VARCHAR2(5 CHAR),
    zgeo1 VARCHAR2(5 CHAR),
    zgeo2 VARCHAR2(5 CHAR),
    reg1 VARCHAR2(5 CHAR),
    reg2 VARCHAR2(5 CHAR),
    clecom1 NUMBER(9),
    clecom2 NUMBER(9),
    ot NUMBER(9),
    ortr NUMBER(9),
    typlot VARCHAR2(5 CHAR),
    etat VARCHAR2(1 CHAR),
    pd VARCHAR2(1 CHAR),
    txcd NUMBER(3),
    txcd2 NUMBER(3),
    soc VARCHAR2(10 CHAR),
    kmsdet NUMBER(5),
    kmsv NUMBER(5),
    tpscond NUMBER(17,9),
    frais NUMBER(12,2),
    seqcp NUMBER(9),
    etatpfv NUMBER(1),
    prst VARCHAR2(12 CHAR),
    mmex VARCHAR2(12 CHAR),
    typc_nch VARCHAR2(2 CHAR),
    etatt VARCHAR2(1 CHAR),
    seqc1 NUMBER(9),
    seqc2 NUMBER(9),
    etatpln NUMBER(1),
    agenu VARCHAR2(8 CHAR),
    fm0_act VARCHAR2(3 CHAR),
    fm1_act VARCHAR2(3 CHAR),
    nbjv NUMBER(17,9),
    nbjf NUMBER(17,9),
    nbjimp1 NUMBER(17,9),
    nbjimp2 NUMBER(17,9),
    nbjimp3 NUMBER(17,9),
    nbjpro NUMBER(17,9),
    seqcimp NUMBER(1),
    nbjimp NUMBER(17,9),
    titrepf VARCHAR2(12 CHAR),
    mmexn VARCHAR2(12 CHAR),
    etatf VARCHAR2(1 CHAR),
    tarif VARCHAR2(8 CHAR),
    typc_pfa VARCHAR2(2 CHAR),
    benne NUMBER(1),
    envp VARCHAR2(12 CHAR),
    tafe NUMBER(9),
    prov NUMBER(1),
    mtacde NUMBER(17,9),
    mttraf NUMBER(17,9),
    rcpfa VARCHAR2(8 CHAR),
    sustax VARCHAR2(1 CHAR),
    mtactr NUMBER(17,9),
    mtnet NUMBER(17,9),
    coutp NUMBER(17,9),
    mttras NUMBER(17,9),
    kms NUMBER(7),
    kmst NUMBER(5),
    tps NUMBER(17,9),
    tpst NUMBER(17,9),
    tpsat NUMBER(17,9),
    tpsac NUMBER(17,9),
    typtp NUMBER(1),
    nbhav NUMBER(17,9),
    nbhap NUMBER(17,9),
    etatcum VARCHAR2(1 CHAR),
    etatca VARCHAR2(1 CHAR),
    seqcpb NUMBER(9),
    kmscnr NUMBER(5),
    etatm NUMBER(1),
    refvoy VARCHAR2(64 CHAR),
    etatnote NUMBER(1),
    etatmis NUMBER(1),
    etatltg NUMBER(1),
    confaff VARCHAR2(1 CHAR),
    kmsva NUMBER(5),
    coutt NUMBER(17,2),
    fcout VARCHAR2(12 CHAR),
    tpsva NUMBER(17,9),
    chktaxephase NUMBER(1),
    tpsv NUMBER(5,2),
    agce VARCHAR2(10 CHAR),
    vtet NUMBER(9),
    CONSTRAINT voya_pk PRIMARY KEY (voya)
);

CREATE TABLE voya_pb (
    id NUMBER(9) NOT NULL,
    agen VARCHAR2(8 CHAR),
    voya NUMBER(9) NOT NULL,
    seqc NUMBER(9),
    lstv_voya_pb NUMBER(9) NOT NULL,
    description CLOB,
    etat NUMBER(2),
    code_agen VARCHAR2(8 CHAR),
    date_maj DATE,
    CONSTRAINT voya_pb_pk PRIMARY KEY (id)
);

CREATE TABLE voya_rp (
    voya_rp_id NUMBER(9) NOT NULL,
    source_calc VARCHAR2(8 CHAR),
    date_calcul DATE,
    mode_calcul NUMBER(2),
    voya NUMBER(9),
    ottp NUMBER(9),
    date_voya DATE,
    trac VARCHAR2(8 CHAR),
    remq1 VARCHAR2(8 CHAR),
    remq2 VARCHAR2(8 CHAR),
    frnt VARCHAR2(10 CHAR),
    frnt_fami_id NUMBER(9),
    taux_rp NUMBER(5,2),
    mtht_eur_vte NUMBER(13,2),
    mtht_eur_ach NUMBER(13,2),
    mtht_eur_deb NUMBER(13,2),
    mtht_eur_deb_inj NUMBER(13,2),
    cout_parc NUMBER(13,2),
    agce_utilisatrice VARCHAR2(10 CHAR),
    coef_voya NUMBER(9,5),
    coef_ortr NUMBER(9,5),
    agce_proprietaire VARCHAR2(10 CHAR),
    CONSTRAINT voya_rp_pk PRIMARY KEY (voya_rp_id)
);

COMMENT ON COLUMN acti.acti IS 'code activité';
COMMENT ON COLUMN acti.lib IS 'libellé';
COMMENT ON COLUMN acti.fm0_amm IS 'famille activité moyen matériel';
COMMENT ON COLUMN acti.fm1_amm IS 'sous-famille';
COMMENT ON COLUMN acti.fm0_amt IS 'famille activité mode de transport';
COMMENT ON COLUMN acti.fm1_amt IS 'sous-famille';
COMMENT ON COLUMN acti.fm0_azt IS 'famille activité zone de transport';
COMMENT ON COLUMN acti.fm1_azt IS 'sous-famille';
COMMENT ON COLUMN acti.fm0_apt IS 'famille activité prestation';
COMMENT ON COLUMN acti.fm1_apt IS 'sous-famille';
COMMENT ON COLUMN acti.fm0_apr IS 'famille activité produit';
COMMENT ON COLUMN acti.fm1_apr IS 'sous-famille';
COMMENT ON COLUMN acti.dcpg1 IS 'code découpage exploitation';
COMMENT ON COLUMN acti.dcpg2 IS 'code découpage taxation';
COMMENT ON COLUMN acti.fmme1 IS 'famille technique du mmex';
COMMENT ON COLUMN acti.fmme2 IS 'sous-famille';
COMMENT ON COLUMN acti.typlot IS 'type de lot par défaut de l''activité';
COMMENT ON COLUMN acti.tarif IS 'code tarif par défaut de l''activité';
COMMENT ON COLUMN acti.utile IS 'code activité utilisée O/N';
COMMENT ON COLUMN acti.unc1 IS 'présence obligatoire de la quantité définie par le parametre ICR C_UNC1';
COMMENT ON COLUMN acti.unc2 IS 'présence obligatoire de la quantité définie par le parametre ICR C_UNC2';
COMMENT ON COLUMN acti.unc3 IS 'présence obligatoire de la quantité définie par le parametre ICR C_UNC3';
COMMENT ON COLUMN acti.unc4 IS 'présence obligatoire de la quantité définie par le parametre ICR C_UNC4';
COMMENT ON COLUMN acti.unc5 IS 'présence obligatoire de la quantité définie par le parametre ICR C_UNC5';
COMMENT ON COLUMN acti.unc6 IS 'présence obligatoire de la quantité définie par le parametre ICR C_UNC6';
COMMENT ON COLUMN acti.unc7 IS 'présence obligatoire de la quantité définie par le parametre ICR C_UNC7';
COMMENT ON COLUMN acti.unc8 IS 'présence obligatoire de la quantité définie par le parametre ICR C_UNC8';
COMMENT ON COLUMN acti.emba IS 'Code emballage';
COMMENT ON COLUMN agen.agen IS 'code agent';
COMMENT ON COLUMN agen.agenp IS 'code agent de la paie';
COMMENT ON COLUMN agen.socemp IS 'code société employeur';
COMMENT ON COLUMN agen.socuti IS 'code société utilisatrice';
COMMENT ON COLUMN agen.socint IS 'code société intérim';
COMMENT ON COLUMN agen.typc_age IS 'code type agent';
COMMENT ON COLUMN agen.typc_ag2 IS 'code type appartenance';
COMMENT ON COLUMN agen.nom IS 'nom';
COMMENT ON COLUMN agen.prenom IS 'prénom';
COMMENT ON COLUMN agen.adr1 IS 'adresse';
COMMENT ON COLUMN agen.cp IS 'code postal';
COMMENT ON COLUMN agen.ville IS 'ville';
COMMENT ON COLUMN agen.pays IS 'pays';
COMMENT ON COLUMN agen.region IS 'code région';
COMMENT ON COLUMN agen.telph IS 'téléphone personnel';
COMMENT ON COLUMN agen.telph2 IS '2ème téléphone';
COMMENT ON COLUMN agen.libtel2 IS 'libellé 2ème téléphone';
COMMENT ON COLUMN agen.telph3 IS '3ème téléphone';
COMMENT ON COLUMN agen.libtel3 IS 'libellé 3ème téléphone';
COMMENT ON COLUMN agen.dtn IS 'date de naissance';
COMMENT ON COLUMN agen.dtdeb IS 'date d''embauche';
COMMENT ON COLUMN agen.dtfin IS 'date de départ';
COMMENT ON COLUMN agen.dtperm IS 'date de validité du permis';
COMMENT ON COLUMN agen.numperm IS 'n° du permis';
COMMENT ON COLUMN agen.dtperm2 IS 'date (permis délivré le)';
COMMENT ON COLUMN agen.permpar IS 'permis délivré par';
COMMENT ON COLUMN agen.dtpas IS 'date de validité du passeport';
COMMENT ON COLUMN agen.numpas IS 'n° du passeport';
COMMENT ON COLUMN agen.fcta IS 'code fonction';
COMMENT ON COLUMN agen.fm0_age IS 'famille agent';
COMMENT ON COLUMN agen.fm1_age IS 'sous-famille agent';
COMMENT ON COLUMN agen.trac IS 'code tracteur habituel';
COMMENT ON COLUMN agen.remq IS 'code remorque habituel';
COMMENT ON COLUMN agen.coutj IS 'coût de revient / jour';
COMMENT ON COLUMN agen.couth IS 'coût de revient / heure';
COMMENT ON COLUMN agen.telcod IS 'n° téléphone codifié';
COMMENT ON COLUMN agen.npermi IS 'n° permis international';
COMMENT ON COLUMN agen.dpermi IS 'date permis international';
COMMENT ON COLUMN agen.utile IS 'code agent utilisé O/N';
COMMENT ON COLUMN agen.fm0_cvo IS 'code famille coût';
COMMENT ON COLUMN agen.fm1_cvo IS 'code sous-famille coût';
COMMENT ON COLUMN agen.connexion IS 'Login de connexion';
COMMENT ON COLUMN agen.flotte IS 'Flotte propre O/N';
COMMENT ON COLUMN agen.parc IS 'PARC';
COMMENT ON COLUMN agen.cltptg IS 'Site Garage';
COMMENT ON COLUMN agen.ptlgg IS 'Site Garage';
COMMENT ON COLUMN agen.tdsccodesite IS 'TDSCCODESITE';
COMMENT ON COLUMN agen.tdsccodesociete IS 'TDSCCODESOCIETE';
COMMENT ON COLUMN agen.email IS 'EMAIL';
COMMENT ON COLUMN agen.is_user IS 'est un utilisateur applicatif';
COMMENT ON COLUMN agen.agce_def IS 'code agence par défaut';
COMMENT ON COLUMN agen.remq2 IS 'code remorque 2';
COMMENT ON COLUMN agen.is_hold_ref IS 'Gestion par Referentiel-Web pour ajout/modification';
COMMENT ON COLUMN agen.clecom IS 'Identifiant de la commune';
COMMENT ON COLUMN clcm.clt IS 'Code Client';
COMMENT ON COLUMN clcm.dtdeb IS 'Date de début de prise en compte du contrat de mandat';
COMMENT ON COLUMN clcm.dtfin IS 'Date de fin de prise en compte du contrat de mandat';
COMMENT ON COLUMN clcm.refcontrat IS 'référence du contrat de mandat';
COMMENT ON COLUMN clts.clt IS 'code client';
COMMENT ON COLUMN clts.motcle IS 'motclé';
COMMENT ON COLUMN clts.ens1 IS 'nom';
COMMENT ON COLUMN clts.adr1 IS 'Adresse';
COMMENT ON COLUMN clts.cp IS 'Code postal';
COMMENT ON COLUMN clts.ville IS 'ville';
COMMENT ON COLUMN clts.pays IS 'pays';
COMMENT ON COLUMN clts.zgeo IS 'code zone géographique';
COMMENT ON COLUMN clts.region IS 'code région';
COMMENT ON COLUMN clts.telint IS 'n° poste';
COMMENT ON COLUMN clts.telph IS 'téléphone';
COMMENT ON COLUMN clts.telcp IS 'télécopie';
COMMENT ON COLUMN clts.telex IS 'télex';
COMMENT ON COLUMN clts.acom IS 'code agent commercial';
COMMENT ON COLUMN clts.modrgt IS 'mode de réglement';
COMMENT ON COLUMN clts.delrgt IS 'délai de réglement';
COMMENT ON COLUMN clts.typrgt IS 'type de réglement';
COMMENT ON COLUMN clts.codeban IS 'code banque';
COMMENT ON COLUMN clts.codegui IS 'code guichet';
COMMENT ON COLUMN clts.numcompte IS 'n° compte';
COMMENT ON COLUMN clts.clerib IS 'clé rib';
COMMENT ON COLUMN clts.agence IS 'agence';
COMMENT ON COLUMN clts.intit IS 'intitulé';
COMMENT ON COLUMN clts.fac_clt IS 'code client à facturer (pour adresse)';
COMMENT ON COLUMN clts.rgt_clt IS 'code client payeur (pour imputation)';
COMMENT ON COLUMN clts.dtapp IS 'date de création';
COMMENT ON COLUMN clts.obsfc IS 'observation facture';
COMMENT ON COLUMN clts.typc_cmc IS 'code type commercial';
COMMENT ON COLUMN clts.typc_dgp IS 'code degré partenariat';
COMMENT ON COLUMN clts.acti IS 'code activité transport (si unique)';
COMMENT ON COLUMN clts.socf IS 'code société facturante (si unique)';
COMMENT ON COLUMN clts.solv IS 'code solvabilité';
COMMENT ON COLUMN clts.arnd IS 'code arrondi';
COMMENT ON COLUMN clts.fm0_tcl IS 'famille tarifaire';
COMMENT ON COLUMN clts.fm1_tcl IS 'sous-famille tarifaire';
COMMENT ON COLUMN clts.fm0_scl IS 'famille statistique';
COMMENT ON COLUMN clts.fm1_scl IS 'sous-famille statistique';
COMMENT ON COLUMN clts.fm0_ent IS 'famille groupe';
COMMENT ON COLUMN clts.fm1_ent IS 'sous-famille groupe';
COMMENT ON COLUMN clts.nomexp IS 'nom exploitant';
COMMENT ON COLUMN clts.posexp IS 'n° poste exploitant';
COMMENT ON COLUMN clts.telexp IS 'téléphone exploitant';
COMMENT ON COLUMN clts.tcpexp IS 'télécopie exploitant';
COMMENT ON COLUMN clts.tlxexp IS 'télex exploitant';
COMMENT ON COLUMN clts.comexp IS 'commentaire d''exploitation';
COMMENT ON COLUMN clts.comcpt IS 'commentaire comptable';
COMMENT ON COLUMN clts.enccde IS 'total encours commande';
COMMENT ON COLUMN clts.encmax IS 'total encours maxi autorisé';
COMMENT ON COLUMN clts.encfac IS 'total encours facture';
COMMENT ON COLUMN clts.enccpt IS 'total encours comptabilité';
COMMENT ON COLUMN clts.compta IS 'client présent en compta O/N';
COMMENT ON COLUMN clts.icg IS 'imputation comptable';
COMMENT ON COLUMN clts.pte IS 'point logistique d''expédition (si unique)';
COMMENT ON COLUMN clts.ptd IS 'point logistique destination (si unique)';
COMMENT ON COLUMN clts.prst IS 'code prestation';
COMMENT ON COLUMN clts.clecom IS 'clé de la commune';
COMMENT ON COLUMN clts.nii IS 'n° d''identification intra-communautaire';
COMMENT ON COLUMN clts.cltpte IS 'code client du ptlog expédition';
COMMENT ON COLUMN clts.cltptd IS 'code client du ptlog destination';
COMMENT ON COLUMN clts.cedex IS 'cédex';
COMMENT ON COLUMN clts.tarif IS 'code tarif';
COMMENT ON COLUMN clts.pfet IS 'code présentation de facture';
COMMENT ON COLUMN clts.jurid IS '(SA, SARL,...)';
COMMENT ON COLUMN clts.capital IS 'capital société du client';
COMMENT ON COLUMN clts.regcom IS 'registre du commerce';
COMMENT ON COLUMN clts.siret IS 'siret';
COMMENT ON COLUMN clts.ape IS 'code ape';
COMMENT ON COLUMN clts.dvfac IS 'code devise';
COMMENT ON COLUMN clts.socrec IS 'code société de recouvrement';
COMMENT ON COLUMN clts.mtgar IS 'montant garanti par la société de recouvrement';
COMMENT ON COLUMN clts.lpaj IS 'code liste des pièces à joindre à la facture';
COMMENT ON COLUMN clts.rlv IS 'édition du relevé de facture O/N';
COMMENT ON COLUMN clts.nblgb IS 'nbre lignes blanches entre 2 OT sur facture';
COMMENT ON COLUMN clts.maxot IS 'nbre maxi d''OT par facture';
COMMENT ON COLUMN clts.acso IS 'code activité du client';
COMMENT ON COLUMN clts.telcod IS 'n° téléphone codifié';
COMMENT ON COLUMN clts.artr IS 'code motif arrêt de trafic';
COMMENT ON COLUMN clts.sctc IS 'code secteur commercial';
COMMENT ON COLUMN clts.maxfac IS 'montant maxi par facture';
COMMENT ON COLUMN clts.typ2_rlc IS 'code type de relance';
COMMENT ON COLUMN clts.typc_ktn IS 'type de kms taxables en national';
COMMENT ON COLUMN clts.typc_kti IS 'type de kms taxables en international';
COMMENT ON COLUMN clts.seuilkms IS 'seuil de basculement du kms FE en trajet';
COMMENT ON COLUMN clts.dtcde1 IS 'date première commande';
COMMENT ON COLUMN clts.dtcde2 IS 'date dernière commande';
COMMENT ON COLUMN clts.dtmodif IS 'date dernière modif de la fiche client';
COMMENT ON COLUMN clts.typc_mdf IS 'mode de détermination date de préfact';
COMMENT ON COLUMN clts.typc_mdt IS 'mode de détermination date de taxation';
COMMENT ON COLUMN clts.typc_pfa IS 'code périodicité';
COMMENT ON COLUMN clts.icgp IS 'code imputation comptable en provision';
COMMENT ON COLUMN clts.lcpf IS 'code controle préfact';
COMMENT ON COLUMN clts.encais IS 'encaissement par le conducteur O/N';
COMMENT ON COLUMN clts.typ2_syn IS 'code type de syndicat';
COMMENT ON COLUMN clts.bonasg IS 'bon à signer O/N';
COMMENT ON COLUMN clts.trjt IS 'code trajet type si unique';
COMMENT ON COLUMN clts.trjtc IS 'code client du trajet type';
COMMENT ON COLUMN clts.ean IS 'code produit';
COMMENT ON COLUMN clts.cltf IS 'client facturable si client = donneur d''ordre';
COMMENT ON COLUMN clts.mmex IS 'code moyen matériel si unique';
COMMENT ON COLUMN clts.agen IS 'code agent qui a créé le client';
COMMENT ON COLUMN clts.srve IS 'code service qui a créé le client';
COMMENT ON COLUMN clts.typc_clt IS 'type de client (FActurable, DOnneur..)';
COMMENT ON COLUMN clts.sustax IS 'suspension de taxe O/N';
COMMENT ON COLUMN clts.vl1 IS 'code VL';
COMMENT ON COLUMN clts.vftrf IS 'V/F (=V si transfert en compta réalisé)';
COMMENT ON COLUMN clts.dttrf IS 'date de transfert compta';
COMMENT ON COLUMN clts.fm0_com IS 'code famille comptable';
COMMENT ON COLUMN clts.fm1_com IS 'code sous-famille comptable';
COMMENT ON COLUMN clts.utile IS 'code client utilisé O/N';
COMMENT ON COLUMN clts.onrec IS 'édition du récépissé O/N';
COMMENT ON COLUMN clts.nic IS 'Code NIC';
COMMENT ON COLUMN clts.siege_clt IS 'SIEGE_CLT';
COMMENT ON COLUMN clts.siren IS 'numero de SIREN';
COMMENT ON COLUMN clts.fma_cvt IS 'Famille vente Gesatel';
COMMENT ON COLUMN clts.fma_ccp IS 'Famille compta Gesatel';
COMMENT ON COLUMN clts.valmo_atl IS 'Valorisation de la main d''oeuvre O/N Gesatel';
COMMENT ON COLUMN clts.valar_atl IS 'Valorisation des articles (V, A, P) Gesatel';
COMMENT ON COLUMN clts.pfi_atl IS 'Petites fournitures O/N';
COMMENT ON COLUMN clts.cpt_atl IS 'Renseigner les écritures comptable O/N Gesatel';
COMMENT ON COLUMN clts.f_vtor_atl IS 'Une facture par vente OR O/N Gesatel';
COMMENT ON COLUMN clts.f_vtar_atl IS 'Une facture par vente Article O/N Gesatel';
COMMENT ON COLUMN clts.f_vh_atl IS 'Une facture par véhicule O/N Gesatel';
COMMENT ON COLUMN clts.notes_atl IS 'NOTES_ATL';
COMMENT ON COLUMN clts.obsliv_atl IS 'Observation livraison';
COMMENT ON COLUMN clts.obsfac_atl IS 'Observation facturation';
COMMENT ON COLUMN clts.code_r_d IS 'Code opération de valorisation des déchets, D => Code d''opération d''élimination des déchets';
COMMENT ON COLUMN clts.is_hold_by_trigger IS 'Maintenu par trigger';
COMMENT ON COLUMN clts.iban IS 'code iban : Composition de l''IBAN (CP) 2 lettres, (CC) 2 chiffres, (BBAN) 30 positions';
COMMENT ON COLUMN clts.bic IS 'Code bic : Composition du BIC Code Banque (LLLL) Code Pays (LL) Code Emplacement (XX) Code Branche (XXX)';
COMMENT ON COLUMN clts.langue IS 'identificateur';
COMMENT ON COLUMN clts.echpal IS 'Echange palette';
COMMENT ON COLUMN clts.f_agce_atl IS 'Prefacturation atelier : permet de preciser s''il faut une par agence O/N';
COMMENT ON COLUMN clts.vl2 IS 'VL2';
COMMENT ON COLUMN clts.id_norme_lavage IS 'Code de la norme Ã  appliquer pour les lavages.';
COMMENT ON COLUMN clts.impro_atl IS 'permet d''indiquer s''il faut générer des voyages improductifs au planning pour ce client. O non (defaut), 1 oui';
COMMENT ON COLUMN clts.activer_adr_manuelle IS 'Activer la saisie d adresse manuelle dans les séquences de la commande';
COMMENT ON COLUMN clts.nii_exo IS 'n° d''identification intra-communautaire pour l''exonération de Tva';
COMMENT ON COLUMN clts.sinari_id IS 'Identifiant du client dans SINARI Network';
COMMENT ON COLUMN clts.unta IS 'Unité de taxation';
COMMENT ON COLUMN clts.fe_adresse IS 'Adresse de récéption (acheteur) utilisée par défaut pour la facture électronique (BT-49, /Invoice /cac:AccountingCustomerParty /cac:Party /cbc:EndpointID)';
COMMENT ON COLUMN clts.fe_type_adresse IS 'Type de l''adresse utilisée pour la facture électronique; si vide, 0225 est utilisé (BT-49-1 /Invoice /cac:AccountingCustomerParty /cac:Party /cbc:EndpointID /@schemeID';
COMMENT ON COLUMN clts.fe_ref_acheteur IS 'Référence acheteur par défaut pour la facture électronique (BT-10, /Invoice /cbc:BuyerReference)';
COMMENT ON COLUMN com.clecom IS 'clé de la commune';
COMMENT ON COLUMN com.pays IS 'code pays';
COMMENT ON COLUMN com.regd IS 'code région distancier';
COMMENT ON COLUMN com.lieu1 IS '= 1 si pointée pour la matrice';
COMMENT ON COLUMN com.lieu2 IS '= 1 si présent dans la matrice';
COMMENT ON COLUMN com.ortho IS 'ORTHO';
COMMENT ON COLUMN com.cp IS 'code postal';
COMMENT ON COLUMN com.insee IS 'code insee';
COMMENT ON COLUMN com.tptd IS 'code type de point distancier';
COMMENT ON COLUMN com.indice IS 'indice';
COMMENT ON COLUMN com.ville IS 'intitulé ville';
COMMENT ON COLUMN com.zgeo IS 'code zone géographique';
COMMENT ON COLUMN com.ztro IS 'code zone TRO';
COMMENT ON COLUMN com.region IS 'code région';
COMMENT ON COLUMN com.cleopti IS 'clé commune OPTI';
COMMENT ON COLUMN com.clemic IS 'clé Michelin';
COMMENT ON COLUMN com.zcarto IS 'zone carto (XXYYY)';
COMMENT ON COLUMN com.cpand IS 'CPAND';
COMMENT ON COLUMN com.utile IS 'UTILE';
COMMENT ON COLUMN fami.pref IS 'code préfixe
ACT = familles techniques du code ACTV
AGE = familles agent
AMM = familles activité des moyens matériel
AMT = familles activité des modes de transport
APR = familles activité des produits
APT = familles activité des prestations
ASO = familles activité des clients
AZT = familles activité des zones de transport
BEN = famille bennes
CPT = familles des compétences
CVO = familles des coûts du voyage
DCP = familles des découpages de territoire
DEC = familles de déclenchements de contrats
DMP = familles détentrices de moyens de production
ENT = fmailles entités (groupes) de clients
EQU = familles équipes
FRA = familles frais
FRT = familles fournitures
NCO =
PAY = familles de pays
SCL = familles stats clients
SCO = familles stats contrats
SEM = familles stats emballages
SPT = familles stats produits transportés
SRE = familles stats remorques
STR = familles stats tracteurs
SVE = familles stats véhicules loués
TCL = familles tarifaires clients
TCO = familles techniques de contrats
TPT = familles tarifaires des produits transportés
TRF = familles tarifaires des prestations
TSP = familles tarifaires des sociétés de production';
COMMENT ON COLUMN fami.fm0 IS 'code famille';
COMMENT ON COLUMN fami.fm1 IS 'code sous-famille';
COMMENT ON COLUMN fami.lib IS 'libellé';
COMMENT ON COLUMN fami.motcle IS 'motclé';
COMMENT ON COLUMN fami.f0 IS 'code famille stat.';
COMMENT ON COLUMN fami.f1 IS 'code sous-famille stat';
COMMENT ON COLUMN fami.icg IS 'imputation comptable';
COMMENT ON COLUMN fami.couth IS 'cout horaire';
COMMENT ON COLUMN fami.coutk IS 'cout kilometrique';
COMMENT ON COLUMN fami.v0 IS 'servira pour mettre du paramétrage spécifique pour le calcul des dates butoir';
COMMENT ON COLUMN fami.calc_h_t IS 'Temps service calcul Heure avec Travail';
COMMENT ON COLUMN fami.calc_jour IS '0 : Jour service calcul jour amplitude (H rÃ©elle : H thÃ©o) / 1 : Jour service calcul Tachy';
COMMENT ON COLUMN fami.calc_h_r IS 'Temps service calcul Heure avec Repos';
COMMENT ON COLUMN fami.calc_h_dd IS 'Temps service calcul Heure avec Dispo Duo';
COMMENT ON COLUMN fami.calc_h_ds IS 'Temps service calcul Heure avec Dispo Solo';
COMMENT ON COLUMN fami.calc_h_c IS 'Temps service calcul Heure avec Conduite';
COMMENT ON COLUMN fami.calc_kms IS 'KMS UTILISES : 0 kms prises carburant / 1 kms Tachy / 2 kms IE';
COMMENT ON COLUMN fami.h_theo_acti_jour IS 'Nombre heure activitÃ© thÃ©orique par jour';
COMMENT ON COLUMN ftec.pref IS 'code préfixe';
COMMENT ON COLUMN ftec.fm0 IS 'code famille';
COMMENT ON COLUMN ftec.fm1 IS 'code sous-famille';
COMMENT ON COLUMN ftec.fm2 IS 'code sous-famille 2';
COMMENT ON COLUMN ftec.lib IS 'libellé';
COMMENT ON COLUMN ftec.motcle IS 'motclé';
COMMENT ON COLUMN ftec.f0 IS 'code famille stat';
COMMENT ON COLUMN ftec.f1 IS 'code sous-famille stat';
COMMENT ON COLUMN ftec.f2 IS 'code sous-famille 2 stat';
COMMENT ON COLUMN ftec.coutkm IS 'cout au km';
COMMENT ON COLUMN ftec.coutj IS 'cout par jour';
COMMENT ON COLUMN ftec.couth IS 'cout horaire';
COMMENT ON COLUMN litg.litg IS 'code';
COMMENT ON COLUMN litg.lib IS 'libellé';
COMMENT ON COLUMN litg.code_externe IS 'code externe';
COMMENT ON COLUMN litg.fm0_ltg IS 'famille litige avec pref=''LTG''';
COMMENT ON COLUMN litg.fm1_ltg IS 'famille litige avec pref=''LTG''';
COMMENT ON COLUMN litg_nat.nature IS 'nature du litige';
COMMENT ON COLUMN litg_nat.lib IS 'libelle';
COMMENT ON COLUMN litg_nat.commentaire IS 'commentaire';
COMMENT ON COLUMN litg_nat.nivint IS 'niveau d''interdiction de prefacturation ==> 0 : pas d''interdiction, 1 : affichage d''un message avant continuation, 2 : interdiction';
COMMENT ON COLUMN litg_nat.utile IS 'UTILE';
COMMENT ON COLUMN lstv.id_lstv IS 'Identifiant';
COMMENT ON COLUMN lstv.pref IS 'Prefixe';
COMMENT ON COLUMN lstv.motcle IS 'Motcle';
COMMENT ON COLUMN lstv.lib IS 'Libellé';
COMMENT ON COLUMN lstv.img IS 'Image associée';
COMMENT ON COLUMN lstv.couleur IS 'Couleur associée';
COMMENT ON COLUMN lstv.isomp IS 'Géré par OMP si = 1 : non supprimable';
COMMENT ON COLUMN ltgo.ltgo IS 'n° interne du litige';
COMMENT ON COLUMN ltgo.seqc IS 'n° séquence';
COMMENT ON COLUMN ltgo.ot IS 'n° OT';
COMMENT ON COLUMN ltgo.ortr IS 'n° interne de l''OT';
COMMENT ON COLUMN ltgo.dte IS 'date de création du litige';
COMMENT ON COLUMN ltgo.litg IS 'code litige';
COMMENT ON COLUMN ltgo.mtltg IS 'montant du litige';
COMMENT ON COLUMN ltgo.mtrbs IS 'montant remboursé par la société';
COMMENT ON COLUMN ltgo.mtass IS 'montant remboursé par l''assurance';
COMMENT ON COLUMN ltgo.etatfin IS 'O/N (= O si litige réglé)';
COMMENT ON COLUMN ltgo.refltg IS 'référence du litige';
COMMENT ON COLUMN ltgo.commentaire IS 'COMMENTAIRE';
COMMENT ON COLUMN ltgo.comfac IS 'note de facturation';
COMMENT ON COLUMN ltgo.interlocuteur IS 'INTERLOCUTEUR';
COMMENT ON COLUMN ltgo.nature IS 'nature du litige';
COMMENT ON COLUMN ltgo.avisoufr IS 'AVISOUFR';
COMMENT ON COLUMN ltgo.dtavisoufr IS 'DTAVISOUFR';
COMMENT ON COLUMN ltgo.dtfac IS 'DTFAC';
COMMENT ON COLUMN ltgo.ean IS 'EAN';
COMMENT ON COLUMN ltgo.emetfac IS 'EMETFAC';
COMMENT ON COLUMN ltgo.mtfac IS 'MTFAC';
COMMENT ON COLUMN ltgo.mtrepercut IS 'MTREPERCUT';
COMMENT ON COLUMN ltgo.numfac IS 'NUMFAC';
COMMENT ON COLUMN ltgo.qte IS 'QTE';
COMMENT ON COLUMN ltgo.qtecoli IS 'QTECOLI';
COMMENT ON COLUMN ltgo.unite IS 'UNITE';
COMMENT ON COLUMN ltgo.mtassprv IS 'MTASSPRV';
COMMENT ON COLUMN ltgo.mtltgprv IS 'MTLTGPRV';
COMMENT ON COLUMN ltgo.mtrbsprv IS 'MTRBSPRV';
COMMENT ON COLUMN ltgo.mtrepercutprv IS 'MTREPERCUTPRV';
COMMENT ON COLUMN ltgo.interlocuteur_interne IS 'interlocuteur interne';
COMMENT ON COLUMN ltgo.dt_cloture IS 'date de cloture';
COMMENT ON COLUMN ltgo.commentaire_client IS 'commentaire client';
COMMENT ON COLUMN ltgo.commentaire2 IS 'commentaire 2';
COMMENT ON COLUMN ltgo.lstv_litige_decl IS 'type de declarant du litige';
COMMENT ON COLUMN ltgo.lstv_litige_resp IS 'type de responsable du litige';
COMMENT ON COLUMN ltgo.dtemtltg IS 'Date du reglement du montant du litige';
COMMENT ON COLUMN ltgo.refmtltg IS 'Reference du reglement du montant du litige';
COMMENT ON COLUMN ltgo.dtemtrbs IS 'Date du reglement du montant société';
COMMENT ON COLUMN ltgo.refmtrbs IS 'Reference du reglement du montant société';
COMMENT ON COLUMN ltgo.dtemtass IS 'Date du reglement du montant assurance';
COMMENT ON COLUMN ltgo.refmtrep IS 'Reference du reglement du montant répercuté';
COMMENT ON COLUMN ltgo.dtemtrep IS 'Date du reglement du montant répercuté';
COMMENT ON COLUMN ltgo.refmtass IS 'Reference du reglement du montant assurance';
COMMENT ON COLUMN ltgo.mtavoir IS 'montant de l''avoir entre l''assurance et la société';
COMMENT ON COLUMN ltgo.mtavoirrep IS 'montant de l''avoir répercuté';
COMMENT ON COLUMN ltgo.dtemtavoir IS 'Date du reglement de l''avoir entre l''assurance et la société';
COMMENT ON COLUMN ltgo.dtemtavoirrep IS 'Date du reglement de l''avoir répercuté';
COMMENT ON COLUMN ltgo.refmtavoir IS 'Reference du reglement de l''avoir entre l''assurance et la société';
COMMENT ON COLUMN ltgo.refmtavoirrep IS 'Reference du reglement de l''avoir répercuté';
COMMENT ON COLUMN ltgo.lstv_statut_perso IS 'Statut personnalisé du litige';
COMMENT ON COLUMN mtfa.id_mtfa IS 'Identifiant';
COMMENT ON COLUMN mtfa.mtfa_type IS '1 ou 2';
COMMENT ON COLUMN mtfa.mtfa_lib IS 'MTFA_LIB';
COMMENT ON COLUMN ortr.ortr IS 'identifiant de la commande';
COMMENT ON COLUMN ortr.dtdosi IS 'date interne de l''OT';
COMMENT ON COLUMN ortr.hdosi IS 'heure interne de l''OT';
COMMENT ON COLUMN ortr.pord IS 'code agent preneur d''ordre';
COMMENT ON COLUMN ortr.dord IS 'code donneur d''ordre';
COMMENT ON COLUMN ortr.ndord IS 'nom de la personne donneur d''ordre';
COMMENT ON COLUMN ortr.acom IS 'code agent commercial';
COMMENT ON COLUMN ortr.apaf IS 'code apporteur d''affaire';
COMMENT ON COLUMN ortr.typc_mrd IS 'mode de réception du dossier (TE, FA, CO, FE, AS, TX, VO...)';
COMMENT ON COLUMN ortr.dtdos IS 'date réception dossier';
COMMENT ON COLUMN ortr.hdos IS 'heure réception dossier';
COMMENT ON COLUMN ortr.typc_ncd IS 'nature du dossier (Cde, Devis, Avoir., HorsT..)';
COMMENT ON COLUMN ortr.contrat IS 'code contrat';
COMMENT ON COLUMN ortr.typc_prv IS 'type de provenance du dossier';
COMMENT ON COLUMN ortr.refdos IS 'référence dossier du client';
COMMENT ON COLUMN ortr.typc_ncp IS 'nature commerciale du dossier (nature du fret)';
COMMENT ON COLUMN ortr.cdeclt IS 'n° commande client';
COMMENT ON COLUMN ortr.refcde IS 'référence commande client';
COMMENT ON COLUMN ortr.ot IS 'n° ordre de transport interne';
COMMENT ON COLUMN ortr.otra IS 'n° ortr de rattachement GL (=ortr GL si OT TE/GL, 0 sinon)';
COMMENT ON COLUMN ortr.otap IS 'n° ortr d''appartenance (=ortr GL si GL, ortr TE si TE, DE)';
COMMENT ON COLUMN ortr.etatc IS 'état commande (C si TE plannifiable)';
COMMENT ON COLUMN ortr.etatr IS 'état réalisation (P=phasé, V=voyage)';
COMMENT ON COLUMN ortr.typc_nto IS 'nature technique de l''OT (TE,DE,GL)';
COMMENT ON COLUMN ortr.typc_mtx IS 'mode de taxation (TE/DE/GL)';
COMMENT ON COLUMN ortr.taxa IS 'taxation (TA=taxable, GR=gratuit)';
COMMENT ON COLUMN ortr.acti IS 'code activité';
COMMENT ON COLUMN ortr.prst IS 'code prestation';
COMMENT ON COLUMN ortr.refot IS 'référence OT';
COMMENT ON COLUMN ortr.typc_trj IS 'type de nature du trajet';
COMMENT ON COLUMN ortr.alre IS '(A)ller, (R)etour ou (T)our';
COMMENT ON COLUMN ortr.inter IS '(I)nternational / (N)ational';
COMMENT ON COLUMN ortr.exprt IS '(E)xport /(I)mport';
COMMENT ON COLUMN ortr.kmsp IS 'kms prévus depuis le trajet type';
COMMENT ON COLUMN ortr.tpsp IS 'temps distancier de l''OT';
COMMENT ON COLUMN ortr.nbjp IS 'nbre de jours prévus';
COMMENT ON COLUMN ortr.trjt IS 'code trajet type';
COMMENT ON COLUMN ortr.trjtc IS 'code client du trajet type';
COMMENT ON COLUMN ortr.typc_ncht IS 'code contrainte horaire du trajet';
COMMENT ON COLUMN ortr.dtce1 IS 'date commande client au plus tôt';
COMMENT ON COLUMN ortr.seqce IS 'n° interne première séquence';
COMMENT ON COLUMN ortr.seqcd IS 'n° interne séquence';
COMMENT ON COLUMN ortr.ean IS 'code produit';
COMMENT ON COLUMN ortr.lib IS 'libellé produit';
COMMENT ON COLUMN ortr.libqte IS 'quantité commandée (en littéral)';
COMMENT ON COLUMN ortr.typlot IS 'type de lot';
COMMENT ON COLUMN ortr.otg IS 'n° ot interne d''origine de la génération de l''avoir (ot qui garde le n° de voyage) ou d''origine de la duplication de type hors transport';
COMMENT ON COLUMN ortr.socf IS 'code société facturante';
COMMENT ON COLUMN ortr.clt IS 'code client facturable';
COMMENT ON COLUMN ortr.exp IS 'code exploitant principal';
COMMENT ON COLUMN ortr.cmr IS 'n° cmr (international)';
COMMENT ON COLUMN ortr.recep IS 'n° récépissé';
COMMENT ON COLUMN ortr.attach IS 'n° d''attachement';
COMMENT ON COLUMN ortr.bsd IS 'n° bon de destruction';
COMMENT ON COLUMN ortr.bord IS 'n° bordereau';
COMMENT ON COLUMN ortr.typc_mdf IS 'code détermination date de pré-facturation';
COMMENT ON COLUMN ortr.dttf IS 'date du transport pour la pré-facturation';
COMMENT ON COLUMN ortr.dtfac IS 'date de la facture';
COMMENT ON COLUMN ortr.fac IS 'n° de facture';
COMMENT ON COLUMN ortr.tarif IS 'code tarif';
COMMENT ON COLUMN ortr.mtnet IS 'montant net client';
COMMENT ON COLUMN ortr.kmsta IS 'kms taxable';
COMMENT ON COLUMN ortr.etatf IS 'état facturation (P=prêt à facturer, F=facturé, E=édité)';
COMMENT ON COLUMN ortr.etatt IS 'état de taxation (T=taxé)';
COMMENT ON COLUMN ortr.typc_pfa IS 'code périodicité de facturation';
COMMENT ON COLUMN ortr.nbchg IS 'nbre de chargements différents';
COMMENT ON COLUMN ortr.nbliv IS 'nbre de livraisons différentes';
COMMENT ON COLUMN ortr.scontrat IS 'code sous-contrat';
COMMENT ON COLUMN ortr.taxe IS 'n° pré-facturation';
COMMENT ON COLUMN ortr.titr IS 'code titre sur facture';
COMMENT ON COLUMN ortr.libqter IS 'libellé quantité réelle (en littéral)';
COMMENT ON COLUMN ortr.kmsmic IS 'nbre de kms trajet distancier';
COMMENT ON COLUMN ortr.kmscnr IS 'nbre de kms trajet CNR';
COMMENT ON COLUMN ortr.kmsfem IS 'nbre de kms trajet FE distancier';
COMMENT ON COLUMN ortr.kmsfec IS 'nbre de kms trajet FE CNR';
COMMENT ON COLUMN ortr.typc_agd IS 'code assistance génération date trajet';
COMMENT ON COLUMN ortr.typc_mdt IS 'mode de détermination date taxation';
COMMENT ON COLUMN ortr.dttax IS 'date de référence pour la taxation';
COMMENT ON COLUMN ortr.etatde IS '0/1(=1 si l''OT possède des OT DE)';
COMMENT ON COLUMN ortr.pointe IS '= R si OT pointé en retour de voyage';
COMMENT ON COLUMN ortr.dttrj IS 'date du trajet';
COMMENT ON COLUMN ortr.agenu IS 'code agent qui a créé l''OT';
COMMENT ON COLUMN ortr.typtar IS 'type de tarif (T)rajet, (C)lient, (A)ctivité ou (M)anuel';
COMMENT ON COLUMN ortr.colis IS 'présence de colisage O/N';
COMMENT ON COLUMN ortr.debours IS 'nbre de lignes de débours générées en taxation';
COMMENT ON COLUMN ortr.etatbo IS 'n° interne du lot du bordereau de crédit associé';
COMMENT ON COLUMN ortr.crt IS '0/1 (=1 si OT généré en CRT)';
COMMENT ON COLUMN ortr.avoir IS 'n° interne de l''OT généré pour donner l''avoir (si typc_ncd = ''C'' et otg <> 0)';
COMMENT ON COLUMN ortr.dtstat IS 'date statistique de l''OT';
COMMENT ON COLUMN ortr.facavo IS 'n° de la facture d''où est généré l''avoir (si typc_ncd = ''A'')';
COMMENT ON COLUMN ortr.nbpt2 IS 'nbre total de séquences';
COMMENT ON COLUMN ortr.nbchg2 IS 'nbre total de chargements';
COMMENT ON COLUMN ortr.nbliv2 IS 'nbre total de livraisons';
COMMENT ON COLUMN ortr.etatv IS '=R si voyage réalisé';
COMMENT ON COLUMN ortr.etatca IS '= R si l''OT a été traité dans ECV';
COMMENT ON COLUMN ortr.etatcum IS '= R si l''OT est passé en cumul';
COMMENT ON COLUMN ortr.vftrf IS '=V/F (=V si l''OT doit passer dans l''interface comptable SAVAM)';
COMMENT ON COLUMN ortr.dttrf IS 'date de transfert';
COMMENT ON COLUMN ortr.mmexn IS 'code moyen matériel nécessaire';
COMMENT ON COLUMN ortr.tipf IS 'code portefeuille';
COMMENT ON COLUMN ortr.cldv IS 'code client divers pour l''adresse de facture';
COMMENT ON COLUMN ortr.clecomf IS 'clé commune FE';
COMMENT ON COLUMN ortr.typtp IS '0/1  (= 1 si OT de type travaux publics)';
COMMENT ON COLUMN ortr.etatdup IS 'Attente, Généré (type duplication TP ABLO)';
COMMENT ON COLUMN ortr.etatcnf IS 'O/N   (=O si confirmation au conducteur)';
COMMENT ON COLUMN ortr.zecoe IS 'code zone d''exploitation première séquence';
COMMENT ON COLUMN ortr.zecod IS 'code zone d''exploitation première séquence';
COMMENT ON COLUMN ortr.ve IS 'ville première séquence';
COMMENT ON COLUMN ortr.vd IS 'ville dernière séquence';
COMMENT ON COLUMN ortr.rege IS 'code region première séquence';
COMMENT ON COLUMN ortr.regd IS 'code région dernière séquence';
COMMENT ON COLUMN ortr.dtcd1 IS 'date commande dernière séquence';
COMMENT ON COLUMN ortr.etatbenne IS '= 1 si présence de séquences bennes (P,R,MB,RO)';
COMMENT ON COLUMN ortr.etatnote IS '=1 si présence de lignes dans le fichier NOTE';
COMMENT ON COLUMN ortr.edtrecep IS 'EDTRECEP';
COMMENT ON COLUMN ortr.kmstp IS 'KMSTP';
COMMENT ON COLUMN ortr.ddev IS 'DDEV';
COMMENT ON COLUMN ortr.agce IS 'AGCE';
COMMENT ON COLUMN ortr.calloff IS 'référence Transwide';
COMMENT ON COLUMN ortr.ttr IS 'référence Transwide';
COMMENT ON COLUMN ortr.typ2_cst IS 'statut de la commande. Le code statut permet identifier une action, ou de donner une signification particulière à une commande. ce code est géré par l''utilisateur et ne déclenche pas d''évennemet particulier.';
COMMENT ON COLUMN ortr.refomp IS 'REFOMP';
COMMENT ON COLUMN ortr.chkkmsta IS 'Indique que le kmsta a été modifié manuellement, "1" Manuel, "0" calcul automatique';
COMMENT ON COLUMN ortr.affaire_id IS 'AFFAIRE_ID';
COMMENT ON COLUMN ortr.contrat2 IS 'code contrat';
COMMENT ON COLUMN ortr.scontrat2 IS 'code sous-contrat';
COMMENT ON COLUMN otsu.ortr IS 'no pièce interne';
COMMENT ON COLUMN otsu.dtdosi IS 'date interne de l''OT';
COMMENT ON COLUMN otsu.hdosi IS 'heure interne de l''OT';
COMMENT ON COLUMN otsu.pord IS 'code agent preneur d''ordre';
COMMENT ON COLUMN otsu.dord IS 'code donneur d''ordre';
COMMENT ON COLUMN otsu.typc_ncd IS 'nature du dossier (Cde, Devis, Avoir., HorsT..)';
COMMENT ON COLUMN otsu.contrat IS 'code contrat';
COMMENT ON COLUMN otsu.refcde IS 'référence commande client';
COMMENT ON COLUMN otsu.ot IS 'n° ordre de transport interne';
COMMENT ON COLUMN otsu.typc_nto IS 'nature technique de l''OT (TE,DE,GL)';
COMMENT ON COLUMN otsu.taxa IS 'taxation (TA=taxable, GR=gratuit)';
COMMENT ON COLUMN otsu.acti IS 'code activité';
COMMENT ON COLUMN otsu.prst IS 'code prestation';
COMMENT ON COLUMN otsu.refot IS 'référence OT';
COMMENT ON COLUMN otsu.trjt IS 'code trajet type';
COMMENT ON COLUMN otsu.trjtc IS 'code client du trajet type';
COMMENT ON COLUMN otsu.clecome IS 'clé commune première séquence';
COMMENT ON COLUMN otsu.dtce1 IS 'date première séquence';
COMMENT ON COLUMN otsu.clecomd IS 'clé commune dernière séquence';
COMMENT ON COLUMN otsu.dtcd1 IS 'date dernière séquence';
COMMENT ON COLUMN otsu.ean IS 'code produit';
COMMENT ON COLUMN otsu.lib IS 'libellé produit';
COMMENT ON COLUMN otsu.libqte IS 'quantité commandée (en littéral)';
COMMENT ON COLUMN otsu.socf IS 'code société facturante';
COMMENT ON COLUMN otsu.clt IS 'code client facturable';
COMMENT ON COLUMN otsu.recep IS 'n° récépissé';
COMMENT ON COLUMN otsu.scontrat IS 'code sous-contrat';
COMMENT ON COLUMN otsu.agenu IS 'code agent qui a créé l''OT';
COMMENT ON COLUMN otsu.colis IS 'présence d''un colisage O/N';
COMMENT ON COLUMN otsu.crt IS '0/1 (=1 si OT généré en CRT)';
COMMENT ON COLUMN otsu.nbchg2 IS 'nbre total de chargements';
COMMENT ON COLUMN otsu.nbliv2 IS 'nbre total de livraisons';
COMMENT ON COLUMN otsu.cldv IS 'code client divers pour l''adresse de facture';
COMMENT ON COLUMN otsu.dtsup IS 'date de suppression de l''OT';
COMMENT ON COLUMN otsu.hsup IS 'heure de suppression';
COMMENT ON COLUMN otsu.agensup IS 'code agent qui a supprimé l''OT';
COMMENT ON COLUMN otsu.id_mtfa IS 'Identifiant motif';
COMMENT ON COLUMN otsu.refomp IS 'REFOMP';
COMMENT ON COLUMN ottp.ottp IS 'identifiant de la phase';
COMMENT ON COLUMN ottp.ortr IS 'identifiant de la commande';
COMMENT ON COLUMN ottp.ot IS 'n° OT';
COMMENT ON COLUMN ottp.voya IS 'identifiant du voyage';
COMMENT ON COLUMN ottp.etatv IS 'état du voyage (R) si réalisé';
COMMENT ON COLUMN ottp.kms IS 'kms distancier de l''OT TP';
COMMENT ON COLUMN ottp.tps IS 'temps distancier de l''OT TP';
COMMENT ON COLUMN ottp.seqce IS 'première séquence de l''OT TP';
COMMENT ON COLUMN ottp.seqcd IS 'dernière séquence de l''OT TP';
COMMENT ON COLUMN ottp.parc IS 'code parc (stat ABLO)';
COMMENT ON COLUMN ottp.etatbo IS 'n° interne du lot du bordereau de crédit associé';
COMMENT ON COLUMN ottp.tipf IS 'code portefeuille';
COMMENT ON COLUMN ottp.mmex IS 'code moyen matériel du voyage';
COMMENT ON COLUMN ottp.ext IS 'code exploitant technique';
COMMENT ON COLUMN ottp.trac IS 'code tracteur';
COMMENT ON COLUMN ottp.remq IS 'code remorque';
COMMENT ON COLUMN ottp.cond1 IS 'code conducteur 1';
COMMENT ON COLUMN ottp.cond2 IS 'code conducteur 2';
COMMENT ON COLUMN ottp.equi IS 'code équipe';
COMMENT ON COLUMN ottp.affrete IS 'code affrété';
COMMENT ON COLUMN ottp.tafe IS 'entête facture affrété (non utilisé)';
COMMENT ON COLUMN ottp.envp IS 'code enveloppe';
COMMENT ON COLUMN ottp.typtp IS 'type de la phase (0=exploit, 1 = benne TP ABLO,  2 = administratif)';
COMMENT ON COLUMN ottp.lg IS 'n° d''ordre';
COMMENT ON COLUMN ottp.mtvtde IS 'montant vente débours (Fam DEB) (ORTR)';
COMMENT ON COLUMN ottp.mtprv IS 'montant provisions (Fam PRO) (ORTR)';
COMMENT ON COLUMN ottp.mtre IS 'montant remises (Fam REM) (ORTR)';
COMMENT ON COLUMN ottp.mtrfa IS 'montant R.F.A. (Fam RFA) (ORTR)';
COMMENT ON COLUMN ottp.mttr IS 'montant transport (ORTR)';
COMMENT ON COLUMN ottp.mttrh IS 'montant hors transport (ORTR)';
COMMENT ON COLUMN ottp.mttra IS 'montant transport assimilé (ORTR)';
COMMENT ON COLUMN ottp.mtnet IS 'montant net client (ORTR)';
COMMENT ON COLUMN ottp.mtacde IS 'mt  achat debours (Fam DEB) de VOYA réparti';
COMMENT ON COLUMN ottp.mttraf IS 'mt affrété du voyage réparti';
COMMENT ON COLUMN ottp.mtactr IS 'montant achat transport (= cout prévisionnel)';
COMMENT ON COLUMN ottp.etatca IS '=R si phase traitée en ECV et cumulable';
COMMENT ON COLUMN ottp.dtr1 IS 'date réelle première séquence de la phase';
COMMENT ON COLUMN ottp.dtr2 IS 'date réelle dernière séquence de la phase';
COMMENT ON COLUMN ottp.ve IS 'ville de la première séquence de la phase';
COMMENT ON COLUMN ottp.vd IS 'ville de la dernière séquence de la phase';
COMMENT ON COLUMN ottp.zecoe IS 'zone exploitation de la première séquence de la phase';
COMMENT ON COLUMN ottp.zecod IS 'zone exploitation de la dernière séquence de la phase';
COMMENT ON COLUMN ottp.rege IS 'région de la première séquence de la phase';
COMMENT ON COLUMN ottp.regd IS 'région de la dernière séquence de la phase';
COMMENT ON COLUMN ottp.cpe IS 'code postal de la première séquence de la phase';
COMMENT ON COLUMN ottp.cpd IS 'code postal de la dernière séquence de la phase';
COMMENT ON COLUMN ottp.clt IS 'code client de l''OT de la phase';
COMMENT ON COLUMN ottp.tarif IS 'Code tarif affrètement.';
COMMENT ON COLUMN ottp.mtafp IS 'MTAFP';
COMMENT ON COLUMN ottp.excluca IS 'EXCLUCA';
COMMENT ON COLUMN ottp.ottpr IS 'OTTPR';
COMMENT ON COLUMN ottp.ref_ottp IS 'REF_OTTP';
COMMENT ON COLUMN ottp.ref_voya IS 'REF_VOYA';
COMMENT ON COLUMN ottp.kmstp IS 'KMSTP';
COMMENT ON COLUMN ottp.chkmanut IS 'CHKMANUT';
COMMENT ON COLUMN ottp.chkcaman IS 'CHKCAMAN';
COMMENT ON COLUMN ottp.coeffcaman IS 'COEFFCAMAN';
COMMENT ON COLUMN ottp.agce IS 'AGCE';
COMMENT ON COLUMN ottp.co2_prev IS 'Kg CO2 prévisionnel phase fourni par le calculateur sur la phase (pas de répartition)';
COMMENT ON COLUMN ottp.co2_calc IS 'Kg CO2 prévisionnel voyage fourni par le calculateur éclaté au prorata qte et kms. (qtePhase*kmPhase)/(qteVoyage*kmVoyage). L''unité qté est donnée par le compteur AXI_UR, ou donnée par unité commune à toutes les phases, ou 1 si aucun des deux';
COMMENT ON COLUMN ottp.co2_reel IS 'Kg CO2 réel du voyage fourni par le mapmatching et éclaté au prorata qte et kms. (qtePhase*kmPhase)/(qteVoyage*kmVoyage). L''unité qté est donnée par le compteur AXI_UR, ou donnée par unité commune à toutes les phases, ou 1 si aucun des deux';
COMMENT ON COLUMN ottp.peage_prev IS 'Cout péage prévisionnel fourni par le calculateur  sur la phase (pas de répartition)';
COMMENT ON COLUMN ottp.peage_calc IS 'Cout péage réel du voyage fourni par le mapmatching et éclaté au prorata qte et kms. (qtePhase*kmPhase)/(qteVoyage*kmVoyage). L''unité qté est donnée par le compteur AXI_UR, ou donnée par unité commune à toutes les phases, ou 1 si aucun des deux';
COMMENT ON COLUMN ottp.peage_reel IS 'Cout péage réel du voyage fourni par le mapmatching et éclaté au prorata qte et kms. (qtePhase*kmPhase)/(qteVoyage*kmVoyage). L''unité qté est donnée par le compteur AXI_UR, ou donnée par unité commune à toutes les phases, ou 1 si aucun des deux';
COMMENT ON COLUMN ottp.ecotaxe_prev IS 'Cout ecotaxe calculé par le calculateur  sur la phase (pas de répartition)';
COMMENT ON COLUMN ottp.ecotaxe_calc IS 'Cout ecotaxe réel du voyage fourni par le mapmatching et éclaté au prorata qte et kms. (qtePhase*kmPhase)/(qteVoyage*kmVoyage). L''unité qté est donnée par le compteur AXI_UR, ou donnée par unité commune à toutes les phases, ou 1 si aucun des deux';
COMMENT ON COLUMN ottp.ecotaxe_reel IS 'Cout ecotaxe réel du voyage fourni par le mapmatching et éclaté au prorata qte et kms. (qtePhase*kmPhase)/(qteVoyage*kmVoyage). L''unité qté est donnée par le compteur AXI_UR, ou donnée par unité commune à toutes les phases, ou 1 si aucun des deux';
COMMENT ON COLUMN ottp.lstv_statut_ottp IS 'statut de la phase. Lien vers LSTV avec PREF=''STATUT_OTTP''';
COMMENT ON COLUMN ottp.ottp_kms IS 'kilomètres phase provenant d''un calculateur externe (ORD)';
COMMENT ON COLUMN pays.pays IS 'code pays';
COMMENT ON COLUMN pays.lib IS 'libellé';
COMMENT ON COLUMN pays.abrg IS 'abrégé';
COMMENT ON COLUMN pays.fm0_pay IS 'famille pays';
COMMENT ON COLUMN pays.fm1_pay IS 'sous-famille';
COMMENT ON COLUMN pays.tn_pays_number IS 'code pays timestore';
COMMENT ON COLUMN pays.pays_ta IS 'code pays teleatlas';
COMMENT ON COLUMN prod.ean IS 'code produit';
COMMENT ON COLUMN prod.design IS 'libellé';
COMMENT ON COLUMN prod.fm0_apr IS 'famille activité produit';
COMMENT ON COLUMN prod.fm1_apr IS 'sous-famille';
COMMENT ON COLUMN prod.fm0_tpt IS 'famille tarifaire produit';
COMMENT ON COLUMN prod.fm1_tpt IS 'sous-famille';
COMMENT ON COLUMN prod.fm0_spt IS 'famille stat produit';
COMMENT ON COLUMN prod.fm1_spt IS 'sous-famille';
COMMENT ON COLUMN prod.arnd IS 'code arrondi';
COMMENT ON COLUMN prod.emba IS 'code emballage';
COMMENT ON COLUMN prod.poidsm IS 'poids moyen par emballage';
COMMENT ON COLUMN prod.volm IS 'volume moyen par emballage';
COMMENT ON COLUMN prod.longm IS 'longueur moyenne par emballage';
COMMENT ON COLUMN prod.largm IS 'largeur moyenne par emballage';
COMMENT ON COLUMN prod.hautm IS 'hauteur moyenne par emballage';
COMMENT ON COLUMN prod.fabric IS 'libellé de fabrication';
COMMENT ON COLUMN prod.dtapp IS 'date de création';
COMMENT ON COLUMN prod.motcle IS 'motclé';
COMMENT ON COLUMN prod.ean2 IS 'code produit code barre';
COMMENT ON COLUMN prod.unite IS 'code unite';
COMMENT ON COLUMN prod.colis IS 'produit supportant un colisage O/N (COLI)';
COMMENT ON COLUMN prod.utpr IS 'produit possédant des unités de taxation O/N (UTPR)';
COMMENT ON COLUMN prod.danger IS 'Produit dangereux O/N';
COMMENT ON COLUMN prod.dgonu IS 'Code ONU';
COMMENT ON COLUMN prod.dgclasse IS 'Code classe';
COMMENT ON COLUMN prod.dgenum IS 'Code énumération';
COMMENT ON COLUMN prod.dgindice IS 'Code indice';
COMMENT ON COLUMN prod.car01 IS 'CAR01';
COMMENT ON COLUMN prod.car02 IS 'CAR02';
COMMENT ON COLUMN prod.car03 IS 'CAR03';
COMMENT ON COLUMN prod.car04 IS 'CAR04';
COMMENT ON COLUMN prod.car05 IS 'CAR05';
COMMENT ON COLUMN prod.car06 IS 'CAR06';
COMMENT ON COLUMN prod.car07 IS 'CAR07';
COMMENT ON COLUMN prod.car08 IS 'CAR08';
COMMENT ON COLUMN prod.car09 IS 'CAR09';
COMMENT ON COLUMN prod.car10 IS 'CAR10';
COMMENT ON COLUMN prod.car11 IS 'CAR11';
COMMENT ON COLUMN prod.car12 IS 'CAR12';
COMMENT ON COLUMN prod.car13 IS 'CAR13';
COMMENT ON COLUMN prod.car14 IS 'CAR14';
COMMENT ON COLUMN prod.car15 IS 'CAR15';
COMMENT ON COLUMN prod.car16 IS 'CAR16';
COMMENT ON COLUMN prod.secable IS 'SECABLE';
COMMENT ON COLUMN prod.typ2_pal IS 'TYP2_PAL';
COMMENT ON COLUMN prod.unpal IS 'Nombre d''unités par palettes';
COMMENT ON COLUMN prod.couleur IS 'COULEUR';
COMMENT ON COLUMN prod.utile IS 'UTILE';
COMMENT ON COLUMN prod.cod_grprod IS 'COD_GRPROD';
COMMENT ON COLUMN prod.ademeach IS 'code ADEMe pour achat (gestion dechets)';
COMMENT ON COLUMN prod.ademeachdesc IS 'ADEMEACHDESC';
COMMENT ON COLUMN prod.ademevte IS 'code ADEME pour vente (gestion dechets)';
COMMENT ON COLUMN prod.ademevtedesc IS 'ADEMEVTEDESC';
COMMENT ON COLUMN prod.ewccode IS 'code EWC (gestion dechets : European Waste Code)';
COMMENT ON COLUMN prod.conv_bale IS 'Code du déchet au sens de la convention de bâle';
COMMENT ON COLUMN prod.ocde IS 'Type de déchet au sens OCDE. Ex : Déchets de métaux et leurs alliages sous forme métallique, non susceptible de dispersion';
COMMENT ON COLUMN prod.is_trash IS 'est un déchet';
COMMENT ON COLUMN prod.bsd IS 'Détermine si le BSD (Bordereau de suivi des dechets) est obligatoire (O/N)';
COMMENT ON COLUMN prod.design_dechet IS 'Désignation du déchet';
COMMENT ON COLUMN prod.consist_dechet IS 'Consistance du déchet ("", "L", "S", "G", pour Indeterminé, Liquide, Solide, Gazeux)';
COMMENT ON COLUMN prod.contraintes IS 'Valeurs des contraintes Axiodis.';
COMMENT ON COLUMN prod.lavage_necessaire IS 'Booleen, indique si un lavage est nécessaire pour le produit';
COMMENT ON COLUMN prod.ordre_affichage IS 'Ordre d''affichage dans Rayonnance';
COMMENT ON COLUMN prod.qtedef IS 'Quantité par défaut, exprimée dans l''unité du produit (utilisé en ajout de commande)';
COMMENT ON COLUMN prod.cat_technique IS 'Catégorie technique';
COMMENT ON COLUMN prst.prst IS 'code prestation';
COMMENT ON COLUMN prst.lib IS 'libellé';
COMMENT ON COLUMN prst.fm0_apt IS 'famille activité prestation';
COMMENT ON COLUMN prst.fm1_apt IS 'sous-famille';
COMMENT ON COLUMN prst.ean IS 'code produit';
COMMENT ON COLUMN prst.acti IS 'code activité';
COMMENT ON COLUMN prst.libt1 IS 'libellé technique 1';
COMMENT ON COLUMN prst.libt2 IS 'libellé technique 2';
COMMENT ON COLUMN prst.mmex IS 'code moyen matériel';
COMMENT ON COLUMN prst.equi IS 'code équipe';
COMMENT ON COLUMN prst.fm0_trf IS 'famille tarifaire prestation';
COMMENT ON COLUMN prst.fm1_trf IS 'sous-famille';
COMMENT ON COLUMN prst.utile IS 'code prestation utilisée O/N';
COMMENT ON COLUMN pste.soc IS 'code société';
COMMENT ON COLUMN pste.pref IS 'code préfixe';
COMMENT ON COLUMN pste.motcle IS 'motclé';
COMMENT ON COLUMN pste.valeur1 IS 'valeur 1';
COMMENT ON COLUMN pste.valeur2 IS 'valeur 2';
COMMENT ON COLUMN qtes.seqc IS 'n° séquence';
COMMENT ON COLUMN qtes.unite IS 'code unité';
COMMENT ON COLUMN qtes.ot IS 'n° OT';
COMMENT ON COLUMN qtes.ottp IS 'n° interne OT TP';
COMMENT ON COLUMN qtes.otap IS 'n° interne d'' appartenance';
COMMENT ON COLUMN qtes.qtecde IS 'qté commande client';
COMMENT ON COLUMN qtes.qtep IS 'qté prévue';
COMMENT ON COLUMN qtes.qtec IS 'qté chargée';
COMMENT ON COLUMN qtes.qtel IS 'qté livrée';
COMMENT ON COLUMN qtes.qtet IS 'qté taxable';
COMMENT ON COLUMN qtes.etatr IS 'ETATR';
COMMENT ON COLUMN qtes.etatc IS 'ETATC';
COMMENT ON COLUMN qtes.otp IS 'n° interne OT TE';
COMMENT ON COLUMN qtes.ots IS 'n° interne OT DE';
COMMENT ON COLUMN r119.code IS 'code tva';
COMMENT ON COLUMN r119.libelle IS 'libellé';
COMMENT ON COLUMN r119.icg IS 'imputation comptable vente';
COMMENT ON COLUMN r119.taux IS 'taux de tva';
COMMENT ON COLUMN r119.icgach IS 'imputation comptable achat';
COMMENT ON COLUMN r119.dtdeb IS 'date début validité taux 1';
COMMENT ON COLUMN r119.icg2 IS 'imputation du 2ème taux';
COMMENT ON COLUMN r119.taux2 IS 'taux2';
COMMENT ON COLUMN r119.icgach2 IS 'imputation achat taux 2';
COMMENT ON COLUMN r119.dtdeb2 IS 'date debut validité taux 2';
COMMENT ON COLUMN r119.taux1 IS 'taux1';
COMMENT ON COLUMN r119.taux3 IS 'taux3';
COMMENT ON COLUMN r119.icgach_immo IS 'compte immo';
COMMENT ON COLUMN r119.icgach2_immo IS 'compte immo';
COMMENT ON COLUMN r119.autoliquidation_taux IS 'taux d''autoliquidation';
COMMENT ON COLUMN r119.autoliquidation_icg IS 'compte vente';
COMMENT ON COLUMN r119.autoliquidation_icgach IS 'compte achat';
COMMENT ON COLUMN r119.note IS 'note permettant de saisir des textes de lois a afficher sur les factures';
COMMENT ON COLUMN r119.fe_cadre_facturation IS 'Code du cadre de facturation (BT-23, /Invoice /cbc:ProfileID)';
COMMENT ON COLUMN r119.fe_categorie_tva IS 'Code catégorie de la TVA selon UN 5305, utilisé pour la facture électronique';
COMMENT ON COLUMN r119.fe_vatex_exemption_code IS 'Code VATEX d’exemption de la TVA';
COMMENT ON COLUMN r119.exigibilite IS 'Exigibilité de la TVA: D = TVA sur les débits, E = TVA sur les encaissements';
COMMENT ON COLUMN remq.remq IS 'code remorque';
COMMENT ON COLUMN remq.motcle IS 'immatriculation';
COMMENT ON COLUMN remq.fm0_sre IS 'famille stat remorque';
COMMENT ON COLUMN remq.fm1_sre IS 'sous-famille';
COMMENT ON COLUMN remq.fm0_rem IS 'famille technique';
COMMENT ON COLUMN remq.fm1_rem IS 'sous-famille technique';
COMMENT ON COLUMN remq.fm2_rem IS 'sous-famille technique 2';
COMMENT ON COLUMN remq.typc_veh IS 'type de véhicule';
COMMENT ON COLUMN remq.dtdeb IS 'date d''entrée initiale';
COMMENT ON COLUMN remq.dtfin IS 'date de sortie définitive';
COMMENT ON COLUMN remq.socpro IS 'code société propriétaire';
COMMENT ON COLUMN remq.socuti IS 'code société utilisatrice';
COMMENT ON COLUMN remq.dtcir IS 'date 1ère circulation';
COMMENT ON COLUMN remq.immaw IS 'immatriculation ww';
COMMENT ON COLUMN remq.dtimma IS 'date immatriculation';
COMMENT ON COLUMN remq.genre IS 'genre';
COMMENT ON COLUMN remq.marque IS 'marque';
COMMENT ON COLUMN remq.tp IS 'type';
COMMENT ON COLUMN remq.serie IS 'n° série du type';
COMMENT ON COLUMN remq.caros IS 'carosserie';
COMMENT ON COLUMN remq.energie IS 'énergie';
COMMENT ON COLUMN remq.puisfic IS 'puissance fiscale';
COMMENT ON COLUMN remq.plassi IS 'places assises';
COMMENT ON COLUMN remq.largext IS 'largeur extérieure';
COMMENT ON COLUMN remq.longext IS 'longueur extérieure';
COMMENT ON COLUMN remq.hautext IS 'hauteur extérieure';
COMMENT ON COLUMN remq.surf IS 'surface';
COMMENT ON COLUMN remq.ptc IS 'poids total à charge';
COMMENT ON COLUMN remq.pv IS 'poids à vide';
COMMENT ON COLUMN remq.ptr IS 'poids total roulant';
COMMENT ON COLUMN remq.dbav IS 'bruit (dBA)';
COMMENT ON COLUMN remq.trmn IS 'régime moteur (tour/mn)';
COMMENT ON COLUMN remq.prefec IS 'préfecture';
COMMENT ON COLUMN remq.refcg IS 'référence carte grise';
COMMENT ON COLUMN remq.dtdom IS 'date changement domicile';
COMMENT ON COLUMN remq.dtcertif IS 'date certificat précédent';
COMMENT ON COLUMN remq.certif IS 'n° certificat précédent';
COMMENT ON COLUMN remq.taxreg IS 'taxe région';
COMMENT ON COLUMN remq.taxpara IS 'taxe parafiscale';
COMMENT ON COLUMN remq.codecg IS 'code carte grise';
COMMENT ON COLUMN remq.numcg IS 'n° carte grise';
COMMENT ON COLUMN remq.largint IS 'largeur intérieure';
COMMENT ON COLUMN remq.longint IS 'longueur intérieure';
COMMENT ON COLUMN remq.hautint IS 'hauteur intérieure';
COMMENT ON COLUMN remq.nbess IS 'nbre d''essieux';
COMMENT ON COLUMN remq.dimpneu IS 'dimension des pneus';
COMMENT ON COLUMN remq.cntce IS 'contenance';
COMMENT ON COLUMN remq.unite IS 'unité de la contenance';
COMMENT ON COLUMN remq.marquec IS 'marque de la carosserie citerne';
COMMENT ON COLUMN remq.nbpal IS 'nbre de palettes';
COMMENT ON COLUMN remq.emba IS 'code emballage';
COMMENT ON COLUMN remq.nbemba IS 'nbre d''emballages';
COMMENT ON COLUMN remq.fm0_age IS 'famille agent';
COMMENT ON COLUMN remq.fm1_age IS 'sous-famille';
COMMENT ON COLUMN remq.cond IS 'code conduteur 1';
COMMENT ON COLUMN remq.cond2 IS 'code conducteur 2';
COMMENT ON COLUMN remq.equi IS 'code équipe';
COMMENT ON COLUMN remq.fm0_tra IS 'famille technique tracteur';
COMMENT ON COLUMN remq.fm1_tra IS 'sous-famille technique tracteur';
COMMENT ON COLUMN remq.fm2_tra IS 'sous-famille technique 2 tracteur';
COMMENT ON COLUMN remq.trac IS 'code tracteur';
COMMENT ON COLUMN remq.coutklo IS 'cout kms location';
COMMENT ON COLUMN remq.coutjlo IS 'cout jour location';
COMMENT ON COLUMN remq.coutslo IS 'cout semaine location';
COMMENT ON COLUMN remq.coutmlo IS 'cout mois location';
COMMENT ON COLUMN remq.neuf IS 'véhicule acheté neuf O/N';
COMMENT ON COLUMN remq.credit IS 'véhicule à crédit O/N';
COMMENT ON COLUMN remq.duree IS 'durée d''utilisation (en année)';
COMMENT ON COLUMN remq.frns IS 'code fournisseur';
COMMENT ON COLUMN remq.pxach IS 'prix d''achat';
COMMENT ON COLUMN remq.pxpneu IS 'prix pneumatiques';
COMMENT ON COLUMN remq.mtfin IS 'montant financé';
COMMENT ON COLUMN remq.typfin IS 'type financement';
COMMENT ON COLUMN remq.valvte IS 'valeur revente';
COMMENT ON COLUMN remq.coutfin IS 'cout financier total';
COMMENT ON COLUMN remq.coutdep IS 'cout dépréciation + intérêts';
COMMENT ON COLUMN remq.coutass IS 'cout assurances';
COMMENT ON COLUMN remq.coutvg IS 'cout vignette / taxe essieu';
COMMENT ON COLUMN remq.coutken IS 'cout km entretien';
COMMENT ON COLUMN remq.coutkpn IS 'cout km pneumatiques';
COMMENT ON COLUMN remq.coutk IS 'cout km';
COMMENT ON COLUMN remq.coutj IS 'cout jour';
COMMENT ON COLUMN remq.couth IS 'cout heure';
COMMENT ON COLUMN remq.dtetude IS 'date étude';
COMMENT ON COLUMN remq.valbilan IS 'valeur au bilan';
COMMENT ON COLUMN remq.valneg IS 'valeur négociable';
COMMENT ON COLUMN remq.clt IS 'code client revente';
COMMENT ON COLUMN remq.dtvte IS 'date revente';
COMMENT ON COLUMN remq.pxvte IS 'prix revente';
COMMENT ON COLUMN remq.refvte IS 'référence vente';
COMMENT ON COLUMN remq.parc IS 'code parc';
COMMENT ON COLUMN remq.socf IS 'code société qui facture';
COMMENT ON COLUMN remq.socas IS 'code société d''assurance';
COMMENT ON COLUMN remq.socfin IS 'code société de financement';
COMMENT ON COLUMN remq.gage IS 'véhicule gagé O/N';
COMMENT ON COLUMN remq.cuve IS 'contenance des cuves';
COMMENT ON COLUMN remq.utile IS 'code remorque utilisé O/N';
COMMENT ON COLUMN remq.fm0_cvo IS 'code famille coût';
COMMENT ON COLUMN remq.fm1_cvo IS 'code sous-famille coût';
COMMENT ON COLUMN remq.catv IS 'code catégorie de véhicule';
COMMENT ON COLUMN remq.typc_mut IS 'mode d''utilisation (de 1 à 4)';
COMMENT ON COLUMN remq.mobilite IS 'pénalibté d''utilisation en minutes';
COMMENT ON COLUMN remq.ptlgg IS 'PTLGG';
COMMENT ON COLUMN remq.cltptg IS 'CLTPTG';
COMMENT ON COLUMN remq.flotte IS 'Flotte propre O/N';
COMMENT ON COLUMN remq.citerneid IS 'CITERNEID';
COMMENT ON COLUMN remq.clts_atl IS 'Client propriétaire du véhicule';
COMMENT ON COLUMN remq.fma_veh IS 'FMA_VEH';
COMMENT ON COLUMN remq.notes_atl IS 'NOTES_ATL';
COMMENT ON COLUMN remq.dtor IS 'Dernière date de mise à jour du kilométrage';
COMMENT ON COLUMN remq.kmsor IS 'KMSOR';
COMMENT ON COLUMN remq.financeduree IS 'Financement : durée du financement en mois';
COMMENT ON COLUMN remq.financedate IS 'Financement : date du contrat';
COMMENT ON COLUMN remq.financemensual IS 'Financement : montant de la mensualité';
COMMENT ON COLUMN remq.cg_d21_cnit IS 'Carte grise D2.1 code national d''identification du type';
COMMENT ON COLUMN remq.cg_d3_nomcommerc IS 'Carte grise D3. Dénomination commerciale';
COMMENT ON COLUMN remq.cg_f1_ptcta IS 'Carte grise F1. Masse en charge maximale techniquement admissible';
COMMENT ON COLUMN remq.cg_g_pts IS 'Carte grise G. Masse du véhicule en service avec carrosserie et dispositif d''attelage en cas de véhicule tracteur de catégorie autre que M1';
COMMENT ON COLUMN remq.cg_j_categoriece IS 'Carte grise J. Catégorie du véhicule (CE)';
COMMENT ON COLUMN remq.cg_j2_carosce IS 'Carte grise J2. Carrosserie (CE)';
COMMENT ON COLUMN remq.cg_k_numrecep IS 'Carte grise K. Numéro de réception par type';
COMMENT ON COLUMN remq.cg_p1_cylindree IS 'Carte grise P1. Cylindrée (en cm3)';
COMMENT ON COLUMN remq.cg_s2_pldebout IS 'Carte grise S2. Nombre de places debout';
COMMENT ON COLUMN remq.cg_v7_co2 IS 'Carte grise V7. CO2(en g/km)';
COMMENT ON COLUMN remq.cg_v9_classe_env IS 'Carte grise V9. Indication de la classe environnementale de réception CE.';
COMMENT ON COLUMN remq.cg_h_dtdebvalcg IS 'Carte grise H. Date de début de validité de la carte grise';
COMMENT ON COLUMN remq.cg_h_dtfinvalcg IS 'Carte grise H. Date de fin de validité de la carte grise';
COMMENT ON COLUMN remq.cg_x1_dtvisite IS 'Carte grise X1. Date du prochain contrôle technique  à la date de délivrance de la carte grise';
COMMENT ON COLUMN remq.cg_y3_taxc02 IS 'Carte grise Y3. Montant de la taxe additionnelle CO2 ou montant de l''écotaxe en euros';
COMMENT ON COLUMN remq.cg_y4_taxgescertif IS 'Carte grise Y4. Montant de la taxe pour gestion du certificat d''immatriculation en euros';
COMMENT ON COLUMN remq.cg_y5_taxachemcertif IS 'Carte grise Y5.  Montant de la taxe pour gestion du certificat d''immatriculation en euros';
COMMENT ON COLUMN remq.cg_y6_taxtotal IS 'Carte grise Y6.  Montant total des taxes et de la redevance en euros';
COMMENT ON COLUMN remq.cg_z1_mentionspe IS 'Carte grise Z1. Mention spéciale';
COMMENT ON COLUMN remq.cg_z2_mentionspe IS 'Carte grise Z2. Mention spéciale';
COMMENT ON COLUMN remq.cg_z3_mentionspe IS 'Carte grise Z3. Mention spéciale';
COMMENT ON COLUMN remq.cg_z4_mentionspe IS 'Carte grise Z1. Mention spéciale';
COMMENT ON COLUMN remq.soc_horsparc IS 'ce champs indique la société de prêt ou de location du véhicule (en lien avec champ horsparc)';
COMMENT ON COLUMN remq.horsparc IS 'ce champs permet de pérciser que le véhicule ne fait pas partie du parc (prêt ou location)';
COMMENT ON COLUMN remq.finance_type IS 'type financement 0=autofinancement,1=crédit,2=lld,3=loa,4=credit bail';
COMMENT ON COLUMN remq.finance_seuilkms IS 'euil kilométrique pour le financement';
COMMENT ON COLUMN remq.finance_amort_type IS 'Type amortissement pour financement : 0 = linéaire, 1 = dégressif';
COMMENT ON COLUMN remq.finance_amort_duree IS 'Durée amortissenent pour financement  en nombre année';
COMMENT ON COLUMN remq.finance_init_kms IS 'kilométrage de départ du véhicule';
COMMENT ON COLUMN remq.finance_init_nbloyers IS 'Nombre de loyers initiaux';
COMMENT ON COLUMN remq.finance_init_loyers IS 'Montant des loyers initiaux';
COMMENT ON COLUMN remq.finance_jours_prod IS 'Nombre de jours de production mensuel';
COMMENT ON COLUMN remq.finance_kms_jour IS 'kilomètrage journalier moyen';
COMMENT ON COLUMN remq.lstv_parc_typevehl IS 'LSTV_PARC_TYPEVEHL';
COMMENT ON COLUMN remq.suspension IS 'type suspension 1 : pneumatique, 0 : autre';
COMMENT ON COLUMN remq.finance_echu IS 'Fin contrat financement location au 1er terme échu';
COMMENT ON COLUMN remq.valvte_type IS 'Valeur résiduelle 0:estimée / 1:garantie';
COMMENT ON COLUMN remq.finance_surcoutkm IS 'Surcoût kilométrique en cas de dépassement du kilométrage du contrat';
COMMENT ON COLUMN remq.remq2 IS 'code remorque 2';
COMMENT ON COLUMN remq.finance_txassu IS 'Taux assurance du crédit';
COMMENT ON COLUMN remq.finance_txinteret IS 'Taux intérêt annuel du crédit';
COMMENT ON COLUMN remq.hrsor IS 'Dernier compteur horaire OR';
COMMENT ON COLUMN remq.valvte_date IS 'Date de valeur résiduelle';
COMMENT ON COLUMN sccm.soc IS 'Code affrete';
COMMENT ON COLUMN sccm.dtdeb IS 'Date de début de prise en compte du contrat de mandat';
COMMENT ON COLUMN sccm.dtfin IS 'Date de fin de prise en compte du contrat de mandat';
COMMENT ON COLUMN sccm.refcontrat IS 'référence du contrat de mandat';
COMMENT ON COLUMN scte.soc IS 'code société';
COMMENT ON COLUMN scte.societe IS 'motclé';
COMMENT ON COLUMN scte.ens1 IS 'nom';
COMMENT ON COLUMN scte.adr1 IS 'adresse';
COMMENT ON COLUMN scte.ville IS 'ville';
COMMENT ON COLUMN scte.cp IS 'code postal';
COMMENT ON COLUMN scte.pays IS 'code pays';
COMMENT ON COLUMN scte.region IS 'code région';
COMMENT ON COLUMN scte.zgeo IS 'code zone géographique';
COMMENT ON COLUMN scte.clecom IS 'clé commune';
COMMENT ON COLUMN scte.telph IS 'n° téléphone';
COMMENT ON COLUMN scte.telint IS 'n° poste';
COMMENT ON COLUMN scte.telec IS 'n° télécopie';
COMMENT ON COLUMN scte.telex IS 'n° télex';
COMMENT ON COLUMN scte.journal IS 'code journal de vente';
COMMENT ON COLUMN scte.devise IS 'code devise';
COMMENT ON COLUMN scte.jurid IS '(SA, SARL...)';
COMMENT ON COLUMN scte.capital IS 'capital de la société';
COMMENT ON COLUMN scte.regcom IS 'registre commerce';
COMMENT ON COLUMN scte.siret IS 'siret';
COMMENT ON COLUMN scte.ape IS 'code ape';
COMMENT ON COLUMN scte.agce IS 'code agence';
COMMENT ON COLUMN scte.srve IS 'code service';
COMMENT ON COLUMN scte.exp IS 'code exploitant';
COMMENT ON COLUMN scte.nomexp IS 'nom';
COMMENT ON COLUMN scte.telexp IS 'n° téléphone exploitant';
COMMENT ON COLUMN scte.posexp IS 'n° poste exploitant';
COMMENT ON COLUMN scte.tcpexp IS 'n° télécopie exploitant';
COMMENT ON COLUMN scte.parc IS 'n° parc';
COMMENT ON COLUMN scte.socf IS 'code société facturante';
COMMENT ON COLUMN scte.fm0_dmp IS 'famille statistique';
COMMENT ON COLUMN scte.fm1_dmp IS 'sous-famille';
COMMENT ON COLUMN scte.fm0_tsp IS 'famille tarifaire';
COMMENT ON COLUMN scte.fm1_tsp IS 'sous-famille';
COMMENT ON COLUMN scte.fm0_ent IS 'famille groupe';
COMMENT ON COLUMN scte.fm1_ent IS 'sous-famille';
COMMENT ON COLUMN scte.typc_pfa IS 'code préfacturation';
COMMENT ON COLUMN scte.div IS 'code division comptable';
COMMENT ON COLUMN scte.typc_soc IS 'type société';
COMMENT ON COLUMN scte.trac IS 'code tracteur si tractionnaire avec un seul véhicule';
COMMENT ON COLUMN scte.remq IS 'code remorque';
COMMENT ON COLUMN scte.icg IS 'code imputation comptable';
COMMENT ON COLUMN scte.modrgt IS 'code mode de réglement';
COMMENT ON COLUMN scte.delrgt IS 'code délai de réglement';
COMMENT ON COLUMN scte.codeban IS 'code banque';
COMMENT ON COLUMN scte.codegui IS 'code guichet';
COMMENT ON COLUMN scte.numcompte IS 'n° compte';
COMMENT ON COLUMN scte.clerib IS 'clé rib';
COMMENT ON COLUMN scte.agence IS 'agence';
COMMENT ON COLUMN scte.intit IS 'intitulé';
COMMENT ON COLUMN scte.telphb IS 'téléphone banque';
COMMENT ON COLUMN scte.dtapp IS 'date crétation';
COMMENT ON COLUMN scte.tarif IS 'code tarif';
COMMENT ON COLUMN scte.contrat IS 'code contrat si véhicule affrété';
COMMENT ON COLUMN scte.licence IS 'code licence si véhicule affrété';
COMMENT ON COLUMN scte.typlice IS 'type licence si véhicule affrété';
COMMENT ON COLUMN scte.comexp IS 'commentaire exploitation';
COMMENT ON COLUMN scte.comcpt IS 'commentaire comptable';
COMMENT ON COLUMN scte.typc_cfm IS 'type confirmation';
COMMENT ON COLUMN scte.cpte IS 'n° compte chez l''affrété';
COMMENT ON COLUMN scte.typrgt IS 'type de réglement';
COMMENT ON COLUMN scte.compta IS 'utilisé en compta O/N';
COMMENT ON COLUMN scte.nii IS 'n° d''identification intra-communautaire';
COMMENT ON COLUMN scte.cedex IS 'cédex';
COMMENT ON COLUMN scte.icrnf IS '0 = compteur facture standard, 1 = pair/impair';
COMMENT ON COLUMN scte.icrnf1 IS 'n° compteur facture standard ou pair';
COMMENT ON COLUMN scte.icrnf2 IS 'n° compteur facture impair';
COMMENT ON COLUMN scte.telcod IS 'n° téléphone codifié';
COMMENT ON COLUMN scte.typ2_aap IS 'code ''associé à pousser''';
COMMENT ON COLUMN scte.artr IS 'code motif arrêt de trafic';
COMMENT ON COLUMN scte.dtaap IS 'date de fin du code ''associé à pousser''';
COMMENT ON COLUMN scte.affrete IS 'code affrété (utilisant le véhicule-associé)';
COMMENT ON COLUMN scte.cond IS 'code conducteur habituel de l''affrété';
COMMENT ON COLUMN scte.dtdisp IS 'date de disponibilité';
COMMENT ON COLUMN scte.mmex IS 'code moyen matériel';
COMMENT ON COLUMN scte.etatmsga IS '0/1 (=1 si message pour l''affrété dans MSGA)';
COMMENT ON COLUMN scte.licence2 IS 'n° licence CEE';
COMMENT ON COLUMN scte.facman IS 'code présentation pour les factures manuelles';
COMMENT ON COLUMN scte.genman IS 'code génération libellé pour les factures manuelles';
COMMENT ON COLUMN scte.vftrf IS 'V/F (=V si interface comptable réalisée)';
COMMENT ON COLUMN scte.dttrf IS 'date dernière interface comptable';
COMMENT ON COLUMN scte.frnt IS 'FRNT';
COMMENT ON COLUMN scte.ss IS 'n° sécurité sociale';
COMMENT ON COLUMN scte.mmexr IS 'MMEXR';
COMMENT ON COLUMN scte.mtstat1 IS 'montant stat mois précédent';
COMMENT ON COLUMN scte.mtstat2 IS 'montant stat mois encours';
COMMENT ON COLUMN scte.anmois1 IS 'année/mois  mtstat1';
COMMENT ON COLUMN scte.anmois2 IS 'année/mois mtstat2';
COMMENT ON COLUMN scte.sustax IS 'Code suspension de taxe Oui ou Non';
COMMENT ON COLUMN scte.arnd IS 'Code arrondi';
COMMENT ON COLUMN scte.frup IS 'FRUP';
COMMENT ON COLUMN scte.utile IS 'code société utilisé O/N';
COMMENT ON COLUMN scte.rptfac IS 'Numero de RPT pour la facturation affrete';
COMMENT ON COLUMN scte.rgt_soc IS 'Code de l''affrete a regler';
COMMENT ON COLUMN scte.nbvoy IS 'NBVOY';
COMMENT ON COLUMN scte.jalach IS 'JALACH';
COMMENT ON COLUMN scte.ptlgg IS 'PTLGG';
COMMENT ON COLUMN scte.cltptg IS 'CLTPTG';
COMMENT ON COLUMN scte.chktarifphase IS 'CHKTARIFPHASE';
COMMENT ON COLUMN scte.chkvlphase IS 'CHKVLPHASE';
COMMENT ON COLUMN scte.nic IS 'code NIC';
COMMENT ON COLUMN scte.siren IS 'numero de SIREN';
COMMENT ON COLUMN scte.vl1 IS 'VL1';
COMMENT ON COLUMN scte.reportlist IS 'REPORTLIST';
COMMENT ON COLUMN scte.dbrup IS 'Rupteur pour facture Debours
Liste à proposer
0 > Facture / Fournisseur
1 > Facture / Fournisseur / vehicule
2 > Facture / Fournisseur / Pays enlev / Pays Dest
3 > Facture / Fournisseur / Vehicule / Pays enlev / Pays Dest
4 > Facture / Fournisseur / Transport national > International
5 > Facture / Fournisseur / Vehicule / Transport national > International';
COMMENT ON COLUMN scte.fac_rup_aff IS 'Rupteur factures affretes';
COMMENT ON COLUMN scte.fac_rup_deb IS 'Rupteur factures débours';
COMMENT ON COLUMN scte.is_hold_by_trigger IS 'Maintenu par trigger';
COMMENT ON COLUMN scte.danger_recep IS 'Champ renseignant le numéro de récépissé d''autorisation de transport de matières dangereuses délivré par les autorités';
COMMENT ON COLUMN scte.danger_valid IS 'Date de fin de validité du récépissé d''autorisation';
COMMENT ON COLUMN scte.danger_dpt IS 'Département d''émission du récépissé';
COMMENT ON COLUMN scte.socrec IS 'Societé de recouvrement de l''affrété';
COMMENT ON COLUMN scte.fm0_scl IS 'Famille statistique';
COMMENT ON COLUMN scte.fm1_scl IS 'Famille statistique';
COMMENT ON COLUMN scte.iban IS 'code iban : Composition de l''IBAN (CP) 2 lettres, (CC) 2 chiffres, (BBAN) 30 positions';
COMMENT ON COLUMN scte.bic IS 'Code bic : Composition du BIC Code Banque (LLLL) Code Pays (LL) Code Emplacement (XX) Code Branche (XXX)';
COMMENT ON COLUMN scte.nfmandat IS 'Numéro de facture pour les affrétés en contrat de mandat';
COMMENT ON COLUMN scte.langue IS 'identificateur';
COMMENT ON COLUMN scte.vl2 IS 'variante logistique no 2';
COMMENT ON COLUMN scte.chkmoyen IS 'Ce champ contient un filtre qui indique les contrôles à réaliser pour le passage de l''état provisoire à affecter d''un voyage.
Filtre 111 ==> Cas d''un affrété Ma société passage de provisoire à affecter dés que tous les moyens sont renseigné
Filtre 100 ==> Cas d''un traco passage de provisoire à affecter dés que cet affrété est affecté à un voyage
Filtre 000 ==> Cas d''un affrété passage de provisoire à affecter dés que cet affrété est affecté à un voyage';
COMMENT ON COLUMN scte.wfprixaff IS 'Activation du workflow de validation des prix auprès de l''affreté (0 = non, 1 = oui)';
COMMENT ON COLUMN scte.note_gedtrans IS 'note affrete renoyée par GEDTRANS';
COMMENT ON COLUMN scte.sinari_id IS 'Identifiant société (affrété) dans SINARI Network';
COMMENT ON COLUMN scte.sinari_utile IS 'Statut SINARI Network: O Membre connecte, N Membre non connecté, C Non membre connecté, I Non membre non connecté, B Bloqué';
COMMENT ON COLUMN scte.id_prefixe1 IS 'Identifiant du préfixe de facturation utilisé en vente';
COMMENT ON COLUMN scte.id_prefixe2 IS 'Identifiant du préfixe de facturation utilisé en achat';
COMMENT ON COLUMN scte.fe_adresse IS 'Adresse d''émission indiquée dans l''UBL de vente; sert a la réception des cycles de vie (BT-34, /Invoice /cac:AccountingSupplierParty /cac:Party /cbc:EndpointID)';
COMMENT ON COLUMN scte.fe_type_adresse IS 'Type de l''adresse utilisée pour l''envoi (vente) de la facture électronique; si vide, 0225 est utilisé (BT-34-1 /Invoice /cac:AccountingSupplierParty /cac:Party /cbc:EndpointID /@schemeID)';
COMMENT ON COLUMN scte.fe_type_adresse_achat IS 'En achat, type de l''adresse de réception de la facture et des cycles de vie; si vide, 0225 est utilisé (valeur reçue dans BT-49-1, /Invoice /cac:AccountingCustomerParty /cac:Party /cbc:EndpointID /@schemeID)';
COMMENT ON COLUMN scte.fe_adresse_achat IS 'En achat, adresse de réception de la facture et des cycles de vie (valeur reçue dans BT-49, /Invoice /cac:AccountingCustomerParty /cac:Party /cbc:EndpointID)';
COMMENT ON COLUMN seqc.seqc IS 'identifiant de la sequence';
COMMENT ON COLUMN seqc.ot IS 'n° OT (0 si RC ou RL)';
COMMENT ON COLUMN seqc.otp IS 'identifiant commande  (0 si RC ou RL)';
COMMENT ON COLUMN seqc.ottp IS 'identifiant de la phase';
COMMENT ON COLUMN seqc.ots IS 'identifiant commande DE [DEPRECATED] (0 si RC ou RL)';
COMMENT ON COLUMN seqc.otap IS 'identifiant commande';
COMMENT ON COLUMN seqc.lgp IS 'n° ligne OT TE';
COMMENT ON COLUMN seqc.lgs IS 'n° ligne OT DE ou GL';
COMMENT ON COLUMN seqc.lgtp IS 'n° ligne OT TP';
COMMENT ON COLUMN seqc.lgv IS 'n °ligne voyage';
COMMENT ON COLUMN seqc.soc IS 'code société exp ou dest';
COMMENT ON COLUMN seqc.ptlg IS 'code point logistique';
COMMENT ON COLUMN seqc.cltpt IS 'code client du ptlog';
COMMENT ON COLUMN seqc.cp IS 'code postal';
COMMENT ON COLUMN seqc.ville IS 'ville';
COMMENT ON COLUMN seqc.clecom IS 'clé commune';
COMMENT ON COLUMN seqc.pays IS 'code pays';
COMMENT ON COLUMN seqc.region IS 'code région';
COMMENT ON COLUMN seqc.actv IS 'code action sur le ptlog';
COMMENT ON COLUMN seqc.ens1 IS 'nom du lieu';
COMMENT ON COLUMN seqc.dtc1 IS 'date client au plus tôt';
COMMENT ON COLUMN seqc.hc1 IS 'heure client au plus tôt';
COMMENT ON COLUMN seqc.dtc2 IS 'date client au plus tard';
COMMENT ON COLUMN seqc.hc2 IS 'heure client au plus tard';
COMMENT ON COLUMN seqc.dtr1 IS 'date réelle arrivée sur site';
COMMENT ON COLUMN seqc.hr1 IS 'heure réelle arrivée sur site';
COMMENT ON COLUMN seqc.dtr2 IS 'date réelle départ du site';
COMMENT ON COLUMN seqc.hr2 IS 'heure réelle départ du site';
COMMENT ON COLUMN seqc.dtp IS 'date prévue';
COMMENT ON COLUMN seqc.hp IS 'heure prévue';
COMMENT ON COLUMN seqc.typc_nch IS 'type contrainte horaire';
COMMENT ON COLUMN seqc.tpsat IS 'temps attente';
COMMENT ON COLUMN seqc.tpsac IS 'temps action';
COMMENT ON COLUMN seqc.etatc IS 'état commande (=V si seqc créée depuis retour du voyage 277,333)';
COMMENT ON COLUMN seqc.kcpt IS 'compteur kilométrique';
COMMENT ON COLUMN seqc.alre IS '(A)ller ou (R)etour';
COMMENT ON COLUMN seqc.voya IS 'n° voyage';
COMMENT ON COLUMN seqc.libqter IS 'libellé quantité réelle';
COMMENT ON COLUMN seqc.zeco IS 'code zone économique';
COMMENT ON COLUMN seqc.zgeo IS 'code zone géographique';
COMMENT ON COLUMN seqc.etatv IS 'état du voyage (P=pointé, R=réalisé, V=insertion en 177 ou action V depuis 100)';
COMMENT ON COLUMN seqc.rdv IS 'n° rendez-vous';
COMMENT ON COLUMN seqc.ztax IS 'code zone de taxation';
COMMENT ON COLUMN seqc.libqte IS 'libellé quantite commande';
COMMENT ON COLUMN seqc.titrepf IS 'code titre portefeuille';
COMMENT ON COLUMN seqc.seqcpes IS 'n° séquence de pesage rattachée';
COMMENT ON COLUMN seqc.ean IS 'code produit si mélange';
COMMENT ON COLUMN seqc.bonpes IS 'n° bon de pesage';
COMMENT ON COLUMN seqc.fm0_ben IS 'code benne déposée';
COMMENT ON COLUMN seqc.fm0_ben2 IS 'code benne reprise';
COMMENT ON COLUMN seqc.kcpt2 IS 'compteur kilométrique de départ du site';
COMMENT ON COLUMN seqc.adr1 IS 'nom de la rue';
COMMENT ON COLUMN seqc.tpsd IS 'temps à déduire';
COMMENT ON COLUMN seqc.etatbenne IS '0/1 (= 1 si séquence de benne liée à HMBE)';
COMMENT ON COLUMN seqc.etatps IS '0/1 (= 1 si séquence lié à un pesage sélectif PRPE)';
COMMENT ON COLUMN seqc.etatltg IS '0/1 (=1 si séquence possède un litige dans LTGO)';
COMMENT ON COLUMN seqc.libqted IS 'LIBQTED';
COMMENT ON COLUMN seqc.seqcr IS 'SEQCR';
COMMENT ON COLUMN seqc.zone_id IS 'ZONE_ID';
COMMENT ON COLUMN seqc.echpal IS 'Echange palette O/N';
COMMENT ON COLUMN seqc.contact IS 'nom de la personne qui signe le BL ou autre document sur la dalle';
COMMENT ON COLUMN seqc.ref1 IS 'Référence 1 (autorisation ou bon de livraison)';
COMMENT ON COLUMN seqc.ref2 IS 'Référence 2 (compte de chargement)';
COMMENT ON COLUMN seqc.nomc IS 'Nom du conducteur';
COMMENT ON COLUMN seqc.refusc IS 'Refus de signer de la part du conducteur';
COMMENT ON COLUMN seqc.nomr IS 'Nom du receptionnaire';
COMMENT ON COLUMN seqc.refusr IS 'Refus de signer de la part du receptionnaire';
COMMENT ON COLUMN seqc.mailr IS 'Mail du receptionnaire';
COMMENT ON COLUMN seqc.groupe IS 'Groupe';
COMMENT ON COLUMN seqc.datebutoir IS 'Date butoir de livraison';
COMMENT ON COLUMN seqc.chkdtplanning IS 'Indique si la date dtr1 a été modifiée pour planification dans une tournée';
COMMENT ON COLUMN seqc.seqc_kms IS 'kilométre depuis la séquence précédente dans le voyage';
COMMENT ON COLUMN seqc.etat_validation_qte_reelle IS 'Etat validé des quantités de la séquence: Oui ou Non';
COMMENT ON COLUMN tafd.voya IS 'n° interne du voyage';
COMMENT ON COLUMN tafd.tafe IS 'n° interne préfacture affrété.';
COMMENT ON COLUMN tafd.tafd IS 'n° ligne interne';
COMMENT ON COLUMN tafd.frnt IS 'code fourniture ou prétexte de taxation';
COMMENT ON COLUMN tafd.lg IS 'n° ligne';
COMMENT ON COLUMN tafd.fm0_frt IS 'famille de fourniture';
COMMENT ON COLUMN tafd.fm1_frt IS 'sous-famille de fourniture';
COMMENT ON COLUMN tafd.natlg IS 'nature ligne  (M)anuelle, (R) Regularisation de débours, (A) Avoir partiel., (T) tarif';
COMMENT ON COLUMN tafd.edite IS 'à éditer O/N';
COMMENT ON COLUMN tafd.reel IS 'réel O/N';
COMMENT ON COLUMN tafd.qte IS 'Quantité';
COMMENT ON COLUMN tafd.pu IS 'prix unitaire';
COMMENT ON COLUMN tafd.mtht IS 'montant ht dans la devise de facturation';
COMMENT ON COLUMN tafd.mtach IS 'montant ht achat';
COMMENT ON COLUMN tafd.cdtva IS 'code tva';
COMMENT ON COLUMN tafd.unite IS 'code unité';
COMMENT ON COLUMN tafd.icg IS 'imputation comptable générale d''achat';
COMMENT ON COLUMN tafd.tarif IS 'code tarif';
COMMENT ON COLUMN tafd.lib IS 'Libellé de la ligne de taxation';
COMMENT ON COLUMN tafd.trifac IS 'n° ligne de classement dans la facture';
COMMENT ON COLUMN tafd.dtacts IS 'date de référence de la ligne  de taxation';
COMMENT ON COLUMN tafd.etatc IS 'N.U.';
COMMENT ON COLUMN tafd.devise IS 'Code devise';
COMMENT ON COLUMN tafd.fixing IS 'Fixing ou cour de la devise lors de la taxation.';
COMMENT ON COLUMN tafd.sustax IS 'suspension de taxe O/N';
COMMENT ON COLUMN tafd.cons IS 'Numero de consommation si rattachement,0 sinon';
COMMENT ON COLUMN tafd.etatcum IS 'Etat cumule oui ou non';
COMMENT ON COLUMN tafd.ottp IS 'numéro de phase si rattachement, 0 sinon';
COMMENT ON COLUMN tafd.etatm IS 'lignes manuelle';
COMMENT ON COLUMN tafd.etatp IS 'lignes pointée';
COMMENT ON COLUMN tafd.ica IS 'imputation analytique d''achat';
COMMENT ON COLUMN tafd.icgges IS 'ICGGES';
COMMENT ON COLUMN tafd.etaticg IS 'ETATICG';
COMMENT ON COLUMN tafd.chktaxephase IS 'CHKTAXEPHASE';
COMMENT ON COLUMN tafd.txrem IS 'taux de remise';
COMMENT ON COLUMN tafd.mtbaserem IS 'montant utilisé pour le calcul de la remise';
COMMENT ON COLUMN tafe.tafe IS 'N° interne préfact';
COMMENT ON COLUMN tafe.cnut IS 'N.U.';
COMMENT ON COLUMN tafe.ptri IS 'Code ptri';
COMMENT ON COLUMN tafe.affrete IS 'Code affrete';
COMMENT ON COLUMN tafe.fac IS 'N° interne de facture';
COMMENT ON COLUMN tafe.prup IS 'Code rupture';
COMMENT ON COLUMN tafe.modrgt IS 'Mode de règlement';
COMMENT ON COLUMN tafe.delrgt IS 'Délai de règlement';
COMMENT ON COLUMN tafe.dtfct IS 'date de facture';
COMMENT ON COLUMN tafe.dtprf IS 'date de préfacturation';
COMMENT ON COLUMN tafe.pfet IS 'N.U.';
COMMENT ON COLUMN tafe.socf IS 'Code société facturée';
COMMENT ON COLUMN tafe.pltp IS 'N.U.';
COMMENT ON COLUMN tafe.etat IS '(E)ditée ou validée, (P)rêt pour batch édition';
COMMENT ON COLUMN tafe.obsfc IS 'Observation de facture';
COMMENT ON COLUMN tafe.txcd IS 'N.U.';
COMMENT ON COLUMN tafe.mtnet IS 'Montant net ht de la facture en devise de la société facturée';
COMMENT ON COLUMN tafe.etatv IS 'N.U.';
COMMENT ON COLUMN tafe.etatm IS 'Facture manuelle O/N';
COMMENT ON COLUMN tafe.mtttc IS 'Montant ttc dans la devise de la société facturée';
COMMENT ON COLUMN tafe.lotedt IS 'N° lot édition batch';
COMMENT ON COLUMN tafe.lpaj IS 'N.U.';
COMMENT ON COLUMN tafe.nbvoy IS 'Nbre de voyage dans la facture';
COMMENT ON COLUMN tafe.dvfct IS 'Code devise facture';
COMMENT ON COLUMN tafe.dvsct IS 'Code devise société facturée';
COMMENT ON COLUMN tafe.fxfct IS 'N.U.';
COMMENT ON COLUMN tafe.fxsct IS 'Fixing devise société facturée';
COMMENT ON COLUMN tafe.mtexo IS 'Montant exo  dans la devise de la société facturée';
COMMENT ON COLUMN tafe.mttva IS 'Montant tva dans la devise de la société facturée';
COMMENT ON COLUMN tafe.mtstax IS 'Montant en suspension de taxe';
COMMENT ON COLUMN tafe.rcpfa IS 'Code résultat du code périodicité';
COMMENT ON COLUMN tafe.vftrf IS 'V/F (=V si transférée en compta)';
COMMENT ON COLUMN tafe.dttrf IS 'Date dernière interface comptable';
COMMENT ON COLUMN tafe.encais IS 'N.U.';
COMMENT ON COLUMN tafe.icg IS 'Compte impputation comptable de l''affreté à régler';
COMMENT ON COLUMN tafe.rgt_afrt IS 'Code de l''affrete a regler';
COMMENT ON COLUMN tafe.facafrt IS 'N° de facture chez l''affrete ou n° de compostage';
COMMENT ON COLUMN tafe.ismandate IS '1 : facture rapprochée avec la facture de l''affrété émise par lui';
COMMENT ON COLUMN tafe.commentaire IS 'COMMENTAIRE';
COMMENT ON COLUMN tafe.bon_a_payer IS 'Bon a payer';
COMMENT ON COLUMN tafe.lstv_bapafrt IS 'Type refus BAP';
COMMENT ON COLUMN tafe.trf_bon_a_payer IS 'transfert bon a payer';
COMMENT ON COLUMN tafe.dttrf_bon_a_payer IS 'Date transfert bon a payer';
COMMENT ON COLUMN tafe.fe_cadre_facturation IS 'Code du cadre de facturation pour la facture électronique';
COMMENT ON COLUMN tafe.fe_adresse_vendeur IS 'Adresse électronique du vendeur pour la facture électronique';
COMMENT ON COLUMN tafe.fe_adresse_acheteur IS 'Adresse électronique de l’acheteur pour la facture électronique';
COMMENT ON COLUMN tafe.fe_adresse_regle_a IS 'Adresse électronique du réglé à pour la facture électronique';
COMMENT ON COLUMN tafe.invoice_id IS 'UUID Sinari Network retourne par POST /api/v1/invoice/e-invoicing';
COMMENT ON COLUMN tafe.fe_type_facture IS 'Code du type de la facture pour la facture électronique (UNTDID 1001)';
COMMENT ON COLUMN tafe.fe_ref_acheteur IS 'Référence de l''acheteur pour la facture électronique (correspond à la balise BT-10 /Invoice/cbc:BuyerReference)';
COMMENT ON COLUMN tafe.fe_type_adresse_vendeur IS 'Type de l''adresse électronique VENDEUR; si vide, la valeur 0225 sera utilisée (lié à BT-34-1, /Invoice/cac:AccountingSupplierParty/cac:Party/cbc:EndpointID/@schemeID)';
COMMENT ON COLUMN tafe.fe_type_adresse_acheteur IS 'Type de l''adresse électronique ACHETEUR; si vide, la valeur 0225 sera utilisée (lié à BT-49-1, /Invoice/cac:AccountingCustomerParty/cac:Party/cbc:EndpointID/@schemeID';
COMMENT ON COLUMN tafe.fe_type_adresse_regle_a IS 'Type de l''adresse électronique réglé à; si vide, la valeur 0225 sera utilisée (lié à EXT-FR-FE-30, /Invoice /cac:PayeeParty /cbc:EndpointID /@schemeID)';
COMMENT ON COLUMN tafe.fe_exigibilite_tva IS 'Code exigibilité de la TVA: 432 pour l''encaissement, 3 pour le débit (/Invoice /cac:InvoicePeriod /cbc:DescriptionCode)';
COMMENT ON COLUMN tafe.technical_status IS 'Statut retourné par Sinari network lors de l’intégration de l''UBL par la PA';
COMMENT ON COLUMN tafe.code_statut_technique IS 'Code du statut retourné par Sinari network lors de l’intégration de l''UBL par la PA';
COMMENT ON COLUMN taxd.ortr IS 'n° interne OT';
COMMENT ON COLUMN taxd.taxe IS 'n° interne préfact';
COMMENT ON COLUMN taxd.taxd IS 'n° ligne interne';
COMMENT ON COLUMN taxd.frnt IS 'code fourniture';
COMMENT ON COLUMN taxd.ot IS 'n° OT';
COMMENT ON COLUMN taxd.lg IS 'n° ligne';
COMMENT ON COLUMN taxd.lg2 IS 'LG2';
COMMENT ON COLUMN taxd.fm0_frt IS 'famille fourniture';
COMMENT ON COLUMN taxd.fm1_frt IS 'sous-famille';
COMMENT ON COLUMN taxd.gene IS 'code génération de libellé';
COMMENT ON COLUMN taxd.natlg IS 'nature ligne (F)acture, (C)lient, (R)emise, (M)anuelle';
COMMENT ON COLUMN taxd.afac IS 'à facturer O/N';
COMMENT ON COLUMN taxd.edite IS 'à éditer O/N';
COMMENT ON COLUMN taxd.reel IS 'réel O/N';
COMMENT ON COLUMN taxd.gere IS 'géré O/N';
COMMENT ON COLUMN taxd.asml IS 'assimilé O/N';
COMMENT ON COLUMN taxd.qte IS 'quantité';
COMMENT ON COLUMN taxd.pu IS 'prix unitaire';
COMMENT ON COLUMN taxd.mtht IS 'montant ht';
COMMENT ON COLUMN taxd.mtach IS 'montant ht achat';
COMMENT ON COLUMN taxd.cdtva IS 'code tva';
COMMENT ON COLUMN taxd.unite IS 'code unité';
COMMENT ON COLUMN taxd.icg IS 'imputation compta générale';
COMMENT ON COLUMN taxd.ica IS 'imputation compta analytique';
COMMENT ON COLUMN taxd.tarif IS 'code tarif';
COMMENT ON COLUMN taxd.lib IS 'libellé';
COMMENT ON COLUMN taxd.fac IS 'n° facture éditée';
COMMENT ON COLUMN taxd.trifac IS 'n° ligne de classement dans la facture';
COMMENT ON COLUMN taxd.typc_ncu IS 'nature du cumul (RE, TO, DN, DT)';
COMMENT ON COLUMN taxd.nivcum IS 'niveau d''édition de la ligne (code niveau)';
COMMENT ON COLUMN taxd.nivord IS 'niveau d''ordonnancement dans le tri';
COMMENT ON COLUMN taxd.otge IS 'n° interne OT générateur de la ligne';
COMMENT ON COLUMN taxd.gene_nto IS 'nature de l''OT en génératin de libellé';
COMMENT ON COLUMN taxd.dtacts IS 'date de la ligne en facturation manuelle';
COMMENT ON COLUMN taxd.etatc IS 'un commentaire existe dans CMLF O/N';
COMMENT ON COLUMN taxd.devise IS 'code devise';
COMMENT ON COLUMN taxd.fixing IS 'fixing';
COMMENT ON COLUMN taxd.sustax IS 'suspension de taxe O/N';
COMMENT ON COLUMN taxd.encais IS 'encaissement O/N';
COMMENT ON COLUMN taxd.purup IS 'PURUP';
COMMENT ON COLUMN taxd.icgges IS 'ICGGES';
COMMENT ON COLUMN taxd.etaticg IS 'ETATICG';
COMMENT ON COLUMN taxd.taxe_from IS 'No de préfacture origine dans le cas d''un split de facture';
COMMENT ON COLUMN taxd.taxeg IS 'N° taxe d''origine pour indiquer les lignes provenant d''un avoir dans la table lignes de facture (TAXD)';
COMMENT ON COLUMN taxd.txrem IS 'taux de remise';
COMMENT ON COLUMN taxd.mtbaserem IS 'montant utilisé pour le calcul de la remise';
COMMENT ON COLUMN taxe.taxe IS 'n° interne préfact';
COMMENT ON COLUMN taxe.cnut IS '24 = pré-fat, 25 = facture, 26 = avoir, 27 = avoir interne (facture electronique)';
COMMENT ON COLUMN taxe.ptri IS 'code ptri';
COMMENT ON COLUMN taxe.clt IS 'code client';
COMMENT ON COLUMN taxe.fac IS 'n° facture éditée';
COMMENT ON COLUMN taxe.prup IS 'code rupture';
COMMENT ON COLUMN taxe.modrgt IS 'mode de réglement';
COMMENT ON COLUMN taxe.delrgt IS 'délai de réglement';
COMMENT ON COLUMN taxe.dtfct IS 'date de facture';
COMMENT ON COLUMN taxe.dtprf IS 'date de préfact';
COMMENT ON COLUMN taxe.pfet IS 'code présentation de facture';
COMMENT ON COLUMN taxe.socf IS 'code société facturante';
COMMENT ON COLUMN taxe.pltp IS 'code lettre type';
COMMENT ON COLUMN taxe.etat IS '(E)ditée, (P)rêt pour batch édition';
COMMENT ON COLUMN taxe.obsfc IS 'observation de facture';
COMMENT ON COLUMN taxe.txcd IS 'code texte bas de facture';
COMMENT ON COLUMN taxe.mtnet IS 'montant net ht de la facture';
COMMENT ON COLUMN taxe.etatv IS 'ETATV';
COMMENT ON COLUMN taxe.etatm IS 'facture manuelle O/N';
COMMENT ON COLUMN taxe.mtttc IS 'montant ttc';
COMMENT ON COLUMN taxe.lotedt IS 'n° lot édition batch';
COMMENT ON COLUMN taxe.lpaj IS 'lcode liste des pièces à joindre';
COMMENT ON COLUMN taxe.nbrot IS 'nbre d''OT dans la facture';
COMMENT ON COLUMN taxe.dvfct IS 'code devise facture';
COMMENT ON COLUMN taxe.dvsct IS 'code devise société facturante';
COMMENT ON COLUMN taxe.fxfct IS 'fixing devise facture';
COMMENT ON COLUMN taxe.fxsct IS 'fixing devise société facturante';
COMMENT ON COLUMN taxe.mtexo IS 'montant exo';
COMMENT ON COLUMN taxe.mttva IS 'montant tva';
COMMENT ON COLUMN taxe.mtstax IS 'montant en suspension de taxe';
COMMENT ON COLUMN taxe.fac_clt IS 'code client à facturer';
COMMENT ON COLUMN taxe.rgt_clt IS 'code client qui règle';
COMMENT ON COLUMN taxe.rcpfa IS 'code résultat du code périodicité';
COMMENT ON COLUMN taxe.vftrf IS 'V/F (=V si transférée en compta)';
COMMENT ON COLUMN taxe.dttrf IS 'date dernière interace comptable';
COMMENT ON COLUMN taxe.acti IS 'code activité';
COMMENT ON COLUMN taxe.encais IS 'encaissée O/N';
COMMENT ON COLUMN taxe.icg IS 'compte comptable client';
COMMENT ON COLUMN taxe.cldv IS 'n° client divers';
COMMENT ON COLUMN taxe.dtenv IS 'date d''envoi de la facture';
COMMENT ON COLUMN taxe.typtp IS 'Facture de type TP = 1, Standard = 0';
COMMENT ON COLUMN taxe.issplit IS 'ISSPLIT';
COMMENT ON COLUMN taxe.ismandate IS '1 : facture rapprochée avec la facture du client émise par lui';
COMMENT ON COLUMN taxe.commentaire IS 'COMMENTAIRE';
COMMENT ON COLUMN taxe.fe_cadre_facturation IS 'Code du cadre de facturation pour la facture électronique (lié à BT-23, /Invoice /cbc:ProfileID)';
COMMENT ON COLUMN taxe.fe_adresse_vendeur IS 'Adresse électronique du vendeur pour la facture électronique (lié à BT-34, /Invoice /cac:AccountingSupplierParty /cac:Party /cbc:EndpointID)';
COMMENT ON COLUMN taxe.fe_adresse_acheteur IS 'Adresse électronique de l''acheteur pour la facture électronique (lié à BT-49, /Invoice /cac:AccountingCustomerParty /cac:Party /cbc:EndpointID)';
COMMENT ON COLUMN taxe.fe_adresse_payeur IS 'Adresse électronique du payeur pour la facture électronique (lié à EXT-FR-FE-52, /Invoice /cac:PaymentMeans /cac:PaymentMandate /cac:PayerParty /cbc:EndpointID)';
COMMENT ON COLUMN taxe.fe_adresse_facture IS 'Adresse électronique du destinataire (facturé à) pour la facture électronique (lié à EXT-FR-FE-98, /Invoice /cac:AccountingCustomerParty /cac:Party /cac:ServiceProviderParty /cac:Party /cbc:EndpointID)';
COMMENT ON COLUMN taxe.invoice_id IS 'UUID Sinari Network retourne par POST /api/v1/invoice/e-invoicing';
COMMENT ON COLUMN taxe.fe_type_facture IS 'Code du type de la facture pour la facture électronique (UNTDID 1001, lié à BT-3, /Invoice /cbc:InvoiceTypeCode)';
COMMENT ON COLUMN taxe.fe_ref_acheteur IS 'Référence de l''acheteur pour la facture électronique (correspond à la balise BT-10 /Invoice/cbc:BuyerReference)';
COMMENT ON COLUMN taxe.fe_type_adresse_vendeur IS 'Type de l''adresse électronique VENDEUR; si vide, la valeur 0225 sera utilisée (lié à BT-34-1, /Invoice/cac:AccountingSupplierParty/cac:Party/cbc:EndpointID/@schemeID)';
COMMENT ON COLUMN taxe.fe_type_adresse_acheteur IS 'Type de l''adresse électronique ACHETEUR; si vide, la valeur 0225 sera utilisée (lié à BT-49-1, /Invoice/cac:AccountingCustomerParty/cac:Party/cbc:EndpointID/@schemeID';
COMMENT ON COLUMN taxe.fe_type_adresse_payeur IS 'Type de l''adresse électronique PAYEUR; si vide, la valeur 0225 sera utilisée (lié à EXT-FR-FE-53, /Invoice/cac:PaymentMeans/cac:PaymentMandate/cac:PayerParty/cbc:EndpointID/@schemeID';
COMMENT ON COLUMN taxe.fe_type_adresse_facture IS 'Type de l''adresse électronique FACTURE; si vide, la valeur 0225 sera utilisée (lié à EXT-FR-FE-99, /Invoice/cac:AccountingCustomerParty/cac:Party/cac:ServiceProviderParty/cac:Party/cbc:EndpointID/@schemeID';
COMMENT ON COLUMN taxe.fe_exigibilite_tva IS 'Code exigibilité de la TVA: 432 pour l''encaissement, 3 pour le débit (lié à BT-8, /Invoice /cac:InvoicePeriod /cbc:DescriptionCode)';
COMMENT ON COLUMN taxe.socrec IS 'code société recouvrement (voir CLTS_FACTOR)';
COMMENT ON COLUMN taxe.technical_status IS 'Statut retourné par Sinari network lors de l’intégration de l''UBL par la PA';
COMMENT ON COLUMN taxe.code_statut_technique IS 'Code du statut retourné par Sinari network lors de l’intégration de l''UBL par la PA';
COMMENT ON COLUMN taxe.avoir IS 'Numéro de la taxe d''avoir associée ou, dans le cas d''un avoir, numéro de la taxe de la facture d''origine';
COMMENT ON COLUMN titr.titr IS 'code';
COMMENT ON COLUMN titr.lib IS 'libellé';
COMMENT ON COLUMN trac.trac IS 'code tracteur';
COMMENT ON COLUMN trac.motcle IS 'immatriculation';
COMMENT ON COLUMN trac.fm0_str IS 'famille stat';
COMMENT ON COLUMN trac.fm1_str IS 'sous-famille';
COMMENT ON COLUMN trac.fm0_tra IS 'famille technique';
COMMENT ON COLUMN trac.fm1_tra IS 'sous-famille technique';
COMMENT ON COLUMN trac.fm2_tra IS 'sous-famille technique 2';
COMMENT ON COLUMN trac.typc_veh IS 'type de véhicule';
COMMENT ON COLUMN trac.dtdeb IS 'date d''entrée initiale';
COMMENT ON COLUMN trac.dtfin IS 'date de sortie définitive';
COMMENT ON COLUMN trac.socpro IS 'code société propriétaire';
COMMENT ON COLUMN trac.socuti IS 'code société utilisatrice';
COMMENT ON COLUMN trac.dtcir IS 'date première circulation';
COMMENT ON COLUMN trac.immaw IS 'immatriculation ww';
COMMENT ON COLUMN trac.dtimma IS 'date immatriculation';
COMMENT ON COLUMN trac.genre IS 'genre';
COMMENT ON COLUMN trac.marque IS 'marque';
COMMENT ON COLUMN trac.tp IS 'type';
COMMENT ON COLUMN trac.serie IS 'n° série du type';
COMMENT ON COLUMN trac.caros IS 'carosserie';
COMMENT ON COLUMN trac.energie IS 'énergie';
COMMENT ON COLUMN trac.puisfic IS 'puissance fiscale';
COMMENT ON COLUMN trac.plassi IS 'places assises';
COMMENT ON COLUMN trac.largext IS 'largeur extérieure';
COMMENT ON COLUMN trac.longext IS 'longueur extérieure';
COMMENT ON COLUMN trac.hautext IS 'hauteur extérieure';
COMMENT ON COLUMN trac.surf IS 'surface';
COMMENT ON COLUMN trac.ptc IS 'poids total à charge';
COMMENT ON COLUMN trac.pv IS 'poids à vide';
COMMENT ON COLUMN trac.ptr IS 'poids total roulant';
COMMENT ON COLUMN trac.dbav IS 'bruit (dBA)';
COMMENT ON COLUMN trac.trmn IS 'régime moteur (tour/mn)';
COMMENT ON COLUMN trac.prefec IS 'préfecture';
COMMENT ON COLUMN trac.refcg IS 'référence carte grise';
COMMENT ON COLUMN trac.dtdom IS 'date changement domicile';
COMMENT ON COLUMN trac.dtcertif IS 'date certificat précédent';
COMMENT ON COLUMN trac.certif IS 'n° certificat précédent';
COMMENT ON COLUMN trac.taxreg IS 'taxe région';
COMMENT ON COLUMN trac.taxpara IS 'taxe parafiscale';
COMMENT ON COLUMN trac.codecg IS 'code carte grise';
COMMENT ON COLUMN trac.numcg IS 'n° carte grise';
COMMENT ON COLUMN trac.largint IS 'largeur intérieure';
COMMENT ON COLUMN trac.longint IS 'longueur intérieure';
COMMENT ON COLUMN trac.hautint IS 'hauteur intérieure';
COMMENT ON COLUMN trac.nbess IS 'nbre d''essieux';
COMMENT ON COLUMN trac.dimpneu IS 'dimension des pneus';
COMMENT ON COLUMN trac.reftach IS 'référence tachygraphe';
COMMENT ON COLUMN trac.refdisc IS 'référence disques';
COMMENT ON COLUMN trac.cntce IS 'contenance';
COMMENT ON COLUMN trac.unite IS 'unité de la contenance';
COMMENT ON COLUMN trac.marquec IS 'marque de la carrosserie citerne';
COMMENT ON COLUMN trac.nbpal IS 'nbre de palettes normalisées';
COMMENT ON COLUMN trac.emba IS 'code emballage';
COMMENT ON COLUMN trac.nbemba IS 'nbre d''emballages';
COMMENT ON COLUMN trac.radtel IS 'n° radio téléphone';
COMMENT ON COLUMN trac.titre IS 'n° titre de transport';
COMMENT ON COLUMN trac.contratf IS 'n° contrat affrêtement si tractionnaire';
COMMENT ON COLUMN trac.dtdebc IS 'date début contrat';
COMMENT ON COLUMN trac.dtfinc IS 'date fin contrat';
COMMENT ON COLUMN trac.licence IS 'no licence';
COMMENT ON COLUMN trac.typlice IS 'type de licence';
COMMENT ON COLUMN trac.fm0_age IS 'famille agent';
COMMENT ON COLUMN trac.fm1_age IS 'sous-famille';
COMMENT ON COLUMN trac.cond IS 'code conducteur 1';
COMMENT ON COLUMN trac.cond2 IS 'code conducteur 2';
COMMENT ON COLUMN trac.equi IS 'code équipe';
COMMENT ON COLUMN trac.fm0_rem IS 'famille technique remorque';
COMMENT ON COLUMN trac.fm1_rem IS 'sous-famille technique';
COMMENT ON COLUMN trac.fm2_rem IS 'sous-famille technique 2';
COMMENT ON COLUMN trac.remq IS 'code remorque';
COMMENT ON COLUMN trac.coutklo IS 'cout km location';
COMMENT ON COLUMN trac.coutjlo IS 'cout jour location';
COMMENT ON COLUMN trac.coutslo IS 'cout semaine location';
COMMENT ON COLUMN trac.coutmlo IS 'cout mois location';
COMMENT ON COLUMN trac.neuf IS 'véhicule acheté neuf O/N';
COMMENT ON COLUMN trac.credit IS 'véhicule à crédit O/N';
COMMENT ON COLUMN trac.frns IS 'code fournisseur';
COMMENT ON COLUMN trac.duree IS 'durée d''utilisation (en année)';
COMMENT ON COLUMN trac.pxach IS 'prix d''achat';
COMMENT ON COLUMN trac.pxpneu IS 'prix pneumatiques';
COMMENT ON COLUMN trac.mtfin IS 'montant financé';
COMMENT ON COLUMN trac.typfin IS 'type financement';
COMMENT ON COLUMN trac.valvte IS 'valeur revente prévisionnelle';
COMMENT ON COLUMN trac.coutfin IS 'cout financier total';
COMMENT ON COLUMN trac.coutdep IS 'cout dépréciation + intérêts';
COMMENT ON COLUMN trac.coutass IS 'cout assurances';
COMMENT ON COLUMN trac.coutvg IS 'cout vignette / taxe essieu';
COMMENT ON COLUMN trac.coutken IS 'cout km entretien';
COMMENT ON COLUMN trac.coutkpn IS 'cout km pneumatique';
COMMENT ON COLUMN trac.coutk IS 'cout km';
COMMENT ON COLUMN trac.coutj IS 'cout jour';
COMMENT ON COLUMN trac.couth IS 'cout heure';
COMMENT ON COLUMN trac.dtetude IS 'date étude';
COMMENT ON COLUMN trac.valbilan IS 'valeur au bilan';
COMMENT ON COLUMN trac.valneg IS 'valeur négociable';
COMMENT ON COLUMN trac.clt IS 'code client revente';
COMMENT ON COLUMN trac.dtvte IS 'date de revente';
COMMENT ON COLUMN trac.pxvte IS 'prix vente';
COMMENT ON COLUMN trac.refvte IS 'référence vente';
COMMENT ON COLUMN trac.parc IS 'n° parc';
COMMENT ON COLUMN trac.socf IS 'code société facturante';
COMMENT ON COLUMN trac.dtdisp IS 'date de disponibilité';
COMMENT ON COLUMN trac.chgut IS 'charge utile';
COMMENT ON COLUMN trac.socas IS 'code société d''assurance';
COMMENT ON COLUMN trac.socfin IS 'code société de financement';
COMMENT ON COLUMN trac.gage IS 'véhicuel gagé O/N';
COMMENT ON COLUMN trac.mtstat1 IS 'montant stat mois précédent';
COMMENT ON COLUMN trac.mtstat2 IS 'montant stat mois encours';
COMMENT ON COLUMN trac.anmois1 IS 'année/mois mtstat1';
COMMENT ON COLUMN trac.anmois2 IS 'année/mois mtstat 2';
COMMENT ON COLUMN trac.utile IS 'code tracteur utilisé O/N';
COMMENT ON COLUMN trac.vftrf IS 'Code transfert de la fiche';
COMMENT ON COLUMN trac.dttrf IS 'Date du dernier transfert';
COMMENT ON COLUMN trac.fm0_cvo IS 'code famille coût';
COMMENT ON COLUMN trac.fm1_cvo IS 'code sous-famille coût';
COMMENT ON COLUMN trac.catv IS 'code catégorie de véhicule';
COMMENT ON COLUMN trac.typc_mut IS 'mode d''utilisation (de 1 à 4)';
COMMENT ON COLUMN trac.mobilite IS 'pénalibté d''utilisation en minutes';
COMMENT ON COLUMN trac.ptlgg IS 'PTLGG';
COMMENT ON COLUMN trac.cltptg IS 'CLTPTG';
COMMENT ON COLUMN trac.flotte IS 'Flotte propre O/N';
COMMENT ON COLUMN trac.citerneid IS 'CITERNEID';
COMMENT ON COLUMN trac.df IS 'DF';
COMMENT ON COLUMN trac.clts_atl IS 'Client propriétaire du véhicule';
COMMENT ON COLUMN trac.fma_veh IS 'FMA_VEH';
COMMENT ON COLUMN trac.notes_atl IS 'NOTES_ATL';
COMMENT ON COLUMN trac.dtor IS 'Dernière date de mise à jour du kilométrage';
COMMENT ON COLUMN trac.kmsor IS 'KMSOR';
COMMENT ON COLUMN trac.financeduree IS 'Financement : durée du financemnet en mois';
COMMENT ON COLUMN trac.financedate IS 'Financement : date du contrat';
COMMENT ON COLUMN trac.financemensual IS 'Financement : montant de la mensualité';
COMMENT ON COLUMN trac.code_mapprofil IS 'Code profile de calcul d''itinéraire';
COMMENT ON COLUMN trac.cg_d21_cnit IS 'Carte grise D2.1 code national d''identification du type';
COMMENT ON COLUMN trac.cg_d3_nomcommerc IS 'Carte grise D3. Dénomination commerciale';
COMMENT ON COLUMN trac.cg_f1_ptcta IS 'Carte grise F1. Masse en charge maximale techniquement admissible';
COMMENT ON COLUMN trac.cg_g_pts IS 'Carte grise G. Masse du véhicule en service avec carrosserie et dispositif d''attelage en cas de véhicule tracteur de catégorie autre que M1';
COMMENT ON COLUMN trac.cg_j_categoriece IS 'Carte grise J. Catégorie du véhicule (CE)';
COMMENT ON COLUMN trac.cg_j2_carosce IS 'Carte grise J2. Carrosserie (CE)';
COMMENT ON COLUMN trac.cg_k_numrecep IS 'Carte grise K. Numéro de réception par type';
COMMENT ON COLUMN trac.cg_p1_cylindree IS 'Carte grise P1. Cylindrée (en cm3)';
COMMENT ON COLUMN trac.cg_s2_pldebout IS 'Carte grise S2. Nombre de places debout';
COMMENT ON COLUMN trac.cg_v7_co2 IS 'Carte grise V7. CO2(en g/km)';
COMMENT ON COLUMN trac.cg_v9_classe_env IS 'Carte grise V9. Indication de la classe environnementale de réception CE.';
COMMENT ON COLUMN trac.classe_euro IS 'Classe euro';
COMMENT ON COLUMN trac.cg_h_dtdebvalcg IS 'Carte grise H. Date de début de validité de la carte grise';
COMMENT ON COLUMN trac.cg_h_dtfinvalcg IS 'Carte grise H. Date de fin de validité de la carte grise';
COMMENT ON COLUMN trac.cg_x1_dtvisite IS 'Carte grise X1. Date du prochain contrôle technique  à la date de délivrance de la carte grise';
COMMENT ON COLUMN trac.cg_y3_taxc02 IS 'Carte grise Y3. Montant de la taxe additionnelle CO2 ou montant de l''écotaxe en euros';
COMMENT ON COLUMN trac.cg_y4_taxgescertif IS 'Carte grise Y4. Montant de la taxe pour gestion du certificat d''immatriculation en euros';
COMMENT ON COLUMN trac.cg_y5_taxachemcertif IS 'Carte grise Y5.  Montant de la taxe pour gestion du certificat d''immatriculation en euros';
COMMENT ON COLUMN trac.cg_y6_taxtotal IS 'Carte grise Y6.  Montant total des taxes et de la redevance en euros';
COMMENT ON COLUMN trac.conso_eqpm IS 'Consommation horaire des équipements du véhicule';
COMMENT ON COLUMN trac.cg_z1_mentionspe IS 'Carte grise Z1. Mention spéciale';
COMMENT ON COLUMN trac.cg_z2_mentionspe IS 'Carte grise Z2. Mention spéciale';
COMMENT ON COLUMN trac.cg_z3_mentionspe IS 'Carte grise Z3. Mention spéciale';
COMMENT ON COLUMN trac.cg_z4_mentionspe IS 'Carte grise Z4. Mention spéciale';
COMMENT ON COLUMN trac.soc_horsparc IS 'ce champs indique la société de prêt ou de location du véhicule (en lien avec champ horsparc)';
COMMENT ON COLUMN trac.horsparc IS 'ce champs permet de pérciser que le véhicule ne fait pas partie du parc (prêt ou location)';
COMMENT ON COLUMN trac.finance_type IS 'type financement 0=autofinancement,1=crédit,2=lld,3=loa,4=credit bail';
COMMENT ON COLUMN trac.finance_seuilkms IS 'seuil kilométrique pour le financement';
COMMENT ON COLUMN trac.finance_amort_type IS 'Type amortissement pour financement : 0 = linéaire, 1 = dégressif';
COMMENT ON COLUMN trac.finance_amort_duree IS 'Durée amortissenent pour financement  en nombre année';
COMMENT ON COLUMN trac.finance_init_kms IS 'kilométrage de départ du véhicule';
COMMENT ON COLUMN trac.finance_init_nbloyers IS 'Nombre de loyers initiaux';
COMMENT ON COLUMN trac.finance_init_loyers IS 'Montant des loyers initiaux';
COMMENT ON COLUMN trac.finance_jours_prod IS 'Nombre de jours de production mensuel';
COMMENT ON COLUMN trac.finance_kms_jour IS 'kilomètrage journalier moyen';
COMMENT ON COLUMN trac.lstv_parc_typevehl IS 'Identifiant';
COMMENT ON COLUMN trac.suspension IS 'type suspension 1 : pneumatique, 0 : autre';
COMMENT ON COLUMN trac.finance_echu IS 'Fin contrat financement location au 1er terme échu';
COMMENT ON COLUMN trac.valvte_type IS 'Valeur résiduelle 0:estimée / 1:garantie';
COMMENT ON COLUMN trac.finance_surcoutkm IS 'Surcoût kilométrique en cas de dépassement du kilométrage du contrat';
COMMENT ON COLUMN trac.remq2 IS 'code remorque 2';
COMMENT ON COLUMN trac.finance_txassu IS 'Taux assurance du crédit';
COMMENT ON COLUMN trac.finance_txinteret IS 'Taux intérêt annuel du crédit';
COMMENT ON COLUMN trac.hrsor IS 'Dernier compteur horaire OR';
COMMENT ON COLUMN trac.valvte_date IS 'Date de valeur résiduelle';
COMMENT ON COLUMN trac.cg_p2_puissnett IS 'Carte grise P2. Puissance nette maximale en Kw (1 cheval DIN = 0,736 Kw)';
COMMENT ON COLUMN typc.pref IS 'ACQ mode d''acquittement
AG2 appartenance des agents (PE=permanent, PR=prêt, IN=intérim)
AGD assistance pour la generation des dates du trajet
AGE types d''agents (PO=preneur d''ordre, EP=expl.principal, ET=expl.techn.,O=conduct,CM=commercial)
CAC type de contrainte action
CAT type de contraintes attente
CFM code de confirmation (1=fax, 2=disquette, 3=modem)
CLT type de client
CMC type commercial
CMT nature du commentaire (TE=Technique, CO=Commentaire, CM=Commercial)
CNF type de confirmation (fax, telex...)
CPF code condition de pre-facturation
CTG catégorie de produit
CTR type contrat (contrat, chantier)
CUM type mois statistique (AN, FR..)
DAT type date statistique (EX, FC, ST...)
DGP type partenariat
DRG date référence pour la génération d''un ot contrat
DTF type détermination du factureur (preneur d''ordre, SOCIETE facturante,tracteur...)
FAF type facture fournisseur ((FA)acture ou (ST)ock)
FRT type fourniture (consommable interne, facturable, divers...)
JFE type procédure dans le cas d''un jour férié
LGC type lignes de consommations ((F)acture, (C)harge ou (R)égul.)
LOT type lot : LS lot sec, PL petit lot
LPA type pièce à joindre : RE récepissé, RL relevé
MDF type mode de détermination de la date de facturation
MDT type mode de détermination de la date de taxation
MME type MMEX (C, T, R, EN GI, GG)
MPA type ligne de mouvement de palettes (R Regul., F= Facturation, E/Sphysique)
MRD type mode de réception de dossier (TE=téléphone, FA=fax, CO=contrat,TX=télex...)
MTX type mode de taxation (DE/TE/GL)
MUT mode utilisation Axiodis
NCD type nature de commande (devis, commande, type)
NCF type nature de confirmation (enlèvement, livraison, action)
NCO nature contrat (Programme, Contractuel)
NCP type nature commerciale de l''ot (P=principal, C=complémentaire, S=secondaire,H=historisable..)
NCR type critère (S=Standard, G=Global, M=Macro)
NCU nature cumul factures
NMO type nature du moyen mis en oeuvre (affrété externe, multi-société...)
NOP type niveau opérationnels (OP, OE, EN ,EE)
NRU nature rupture des binômes (VL,TA)
NTB nature binôme
NTM nature mini
NTT nature tarif (négocié, payant-pour...)
NTX nature taxation. LP(Livraison particulier), C(Client par défaut)
OBJ type objet de réclamation
ODR type décalage de date (JO, MO...)
PFA périodicité de facturation
PRD périodicité de relance devis
PRV type provenance (lamy, direct, confrère...)
PTL type point logistique (chargement, douane, lavage...)
RCH type niveau de respect contrainte horaire
REF mode calcul de la zone refot de l''OT
REM type zone servant de base pour le calcul de la remise (TR, HT, TA, NT)
RSV type mode de demande de réservation
SOC type société (affrété, tractionnaire, société du groupe)
SOL type solution
SPG support génération du contrat
TRH tranches horaires
TRJ type trajet (MU=multi-point, MP=multi-produit, LO=lot sec, GR=groupage)
VEH type vehicule(MO=moteur, TR=tracté, LO=loué)
VOY type voyage (A)ller, (R)etour, (T)riangle, (I)mproductif';
COMMENT ON COLUMN typc.typc IS 'code type';
COMMENT ON COLUMN typc.lib IS 'libellé';
COMMENT ON COLUMN typc.img IS 'IMG';
COMMENT ON COLUMN typc.icon IS 'Nom d''icône';
COMMENT ON COLUMN typc.icon_color IS 'Couleur de l''icône';
COMMENT ON COLUMN voya.kmscnra IS 'Kms à vide TRO';
COMMENT ON COLUMN voya.national IS 'National O/N';
COMMENT ON COLUMN voya.voya IS 'identifiant du voyage';
COMMENT ON COLUMN voya.ext IS 'code exploitant technique';
COMMENT ON COLUMN voya.acti IS 'code activité';
COMMENT ON COLUMN voya.typc_voy IS 'type de voyage';
COMMENT ON COLUMN voya.affrete IS 'code affrété';
COMMENT ON COLUMN voya.trac IS 'code tracteur';
COMMENT ON COLUMN voya.remq IS 'code remorque';
COMMENT ON COLUMN voya.cond1 IS 'code conducteur 1';
COMMENT ON COLUMN voya.cond2 IS 'code conducteur 2';
COMMENT ON COLUMN voya.equi IS 'code équipe';
COMMENT ON COLUMN voya.dt1 IS 'date réelle d''arrivée sur site';
COMMENT ON COLUMN voya.dt2 IS 'date';
COMMENT ON COLUMN voya.h1 IS 'Heure';
COMMENT ON COLUMN voya.h2 IS 'Heure';
COMMENT ON COLUMN voya.kcpt1 IS 'kms compteur du tracteur';
COMMENT ON COLUMN voya.kcpt2 IS 'kms compteur du tracteur';
COMMENT ON COLUMN voya.cp1 IS 'code postal';
COMMENT ON COLUMN voya.cp2 IS 'code postal';
COMMENT ON COLUMN voya.v1 IS 'Ville';
COMMENT ON COLUMN voya.v2 IS 'Ville';
COMMENT ON COLUMN voya.zeco1 IS 'code zone économique';
COMMENT ON COLUMN voya.zeco2 IS 'code zone économqiue';
COMMENT ON COLUMN voya.zgeo1 IS 'code zone géographique';
COMMENT ON COLUMN voya.zgeo2 IS 'code zone géographique';
COMMENT ON COLUMN voya.reg1 IS 'code région';
COMMENT ON COLUMN voya.reg2 IS 'code région';
COMMENT ON COLUMN voya.clecom1 IS 'clé de la commune';
COMMENT ON COLUMN voya.clecom2 IS 'clé de la commune';
COMMENT ON COLUMN voya.ot IS 'n° OT (si unique dans voyage)';
COMMENT ON COLUMN voya.ortr IS 'n° OT interne (si unique dans voyage)';
COMMENT ON COLUMN voya.typlot IS 'TYPLOT';
COMMENT ON COLUMN voya.etat IS '(R) si réalisé, (N) sinon';
COMMENT ON COLUMN voya.pd IS '(P)rovisoire, (A)ffecté, (D)éfinitif, (R)éalisé';
COMMENT ON COLUMN voya.txcd IS 'code texte pré-défini (bas de voyage)';
COMMENT ON COLUMN voya.txcd2 IS 'code texte pré-défini (haut du voyage)';
COMMENT ON COLUMN voya.soc IS 'code société qui réalise le voyage';
COMMENT ON COLUMN voya.kmsdet IS 'total kms détour';
COMMENT ON COLUMN voya.kmsv IS 'total kms à vide';
COMMENT ON COLUMN voya.tpscond IS 'temps total de conduite';
COMMENT ON COLUMN voya.frais IS 'montant total des frais';
COMMENT ON COLUMN voya.seqcp IS 'no dernière séquence pointée';
COMMENT ON COLUMN voya.etatpfv IS '0/1 (=1 si présence en portefeuille de voyage (pd = A,''))';
COMMENT ON COLUMN voya.prst IS 'code prestation';
COMMENT ON COLUMN voya.mmex IS 'code moyen matériel d''exploitation';
COMMENT ON COLUMN voya.typc_nch IS 'nature de contrainte horaire';
COMMENT ON COLUMN voya.etatt IS 'état taxation du voyage';
COMMENT ON COLUMN voya.seqc1 IS 'n° interne de la première séquence du voyage';
COMMENT ON COLUMN voya.seqc2 IS 'n° interne de la dernière sequence du voyage';
COMMENT ON COLUMN voya.etatpln IS '0/1 (=1 si le voyage n''est plus visible en planning PLN (le voyage suivant est ''D'' ou ''R''))';
COMMENT ON COLUMN voya.agenu IS 'code agent qui a validé la réalisation du voyage';
COMMENT ON COLUMN voya.fm0_act IS 'famille technique de l''activité du voyage';
COMMENT ON COLUMN voya.fm1_act IS 'sous-famille';
COMMENT ON COLUMN voya.nbjv IS 'nbre de jours total du voyage';
COMMENT ON COLUMN voya.nbjf IS 'nbre de jours fériés';
COMMENT ON COLUMN voya.nbjimp1 IS 'nbre de jours improductifs «confort»';
COMMENT ON COLUMN voya.nbjimp2 IS 'nbre de jours improductifs «technique»';
COMMENT ON COLUMN voya.nbjimp3 IS 'nbre de jours improductifs «véhicule occasion»';
COMMENT ON COLUMN voya.nbjpro IS 'nbre de jours productifs (total - fériés - improd.)';
COMMENT ON COLUMN voya.seqcimp IS '01/ (=1 s''il existe une séquence improd.)';
COMMENT ON COLUMN voya.nbjimp IS 'nbre de jours total improductifs';
COMMENT ON COLUMN voya.titrepf IS 'code titre du portefeuille';
COMMENT ON COLUMN voya.mmexn IS 'code moyen matériel nécessaire';
COMMENT ON COLUMN voya.etatf IS 'Etat de facturation du voyage';
COMMENT ON COLUMN voya.tarif IS 'Code tarif lié au voyage';
COMMENT ON COLUMN voya.typc_pfa IS 'Code périodicité rattaché au voyage';
COMMENT ON COLUMN voya.benne IS '0/1 (= 1 si présence de benne dans le voyage)';
COMMENT ON COLUMN voya.envp IS 'code enveloppe';
COMMENT ON COLUMN voya.tafe IS 'n° entête prefacturation affrété';
COMMENT ON COLUMN voya.prov IS '0/1 (=1 si voyage provisoire créé en planning)';
COMMENT ON COLUMN voya.mtacde IS 'mt achat débours (Fam DEB) (CONS)';
COMMENT ON COLUMN voya.mttraf IS 'montant transport de l''affrété du voyage';
COMMENT ON COLUMN voya.rcpfa IS 'Code de rupture de pre-facturation  sur périodicité';
COMMENT ON COLUMN voya.sustax IS 'Code suspension de taxe Oui ou Non';
COMMENT ON COLUMN voya.mtactr IS 'montant achat transport';
COMMENT ON COLUMN voya.mtnet IS 'montant net vente des phases d''OT';
COMMENT ON COLUMN voya.coutp IS 'cout prévisionnel du voyage';
COMMENT ON COLUMN voya.mttras IS 'montant transport de l''associé du voyage';
COMMENT ON COLUMN voya.kms IS 'kms total réel du voyage';
COMMENT ON COLUMN voya.kmst IS 'kms total théorique du voyage';
COMMENT ON COLUMN voya.tps IS 'temps total réel du voyage';
COMMENT ON COLUMN voya.tpst IS 'temps total théorique du voyage';
COMMENT ON COLUMN voya.tpsat IS 'temps d''attente total du voyage';
COMMENT ON COLUMN voya.tpsac IS 'temps d''action total du voyage';
COMMENT ON COLUMN voya.typtp IS '01/  (= 1 si voyage de type Travaux Publics)';
COMMENT ON COLUMN voya.nbhav IS 'nbre d''heures restant au conducteur avant  voyage';
COMMENT ON COLUMN voya.nbhap IS 'nbre d''heures restant au conducteur après voyage';
COMMENT ON COLUMN voya.etatcum IS '=R si cumulé';
COMMENT ON COLUMN voya.etatca IS '=R si éclatement des ca réalisé';
COMMENT ON COLUMN voya.seqcpb IS 'no de la sequence d''alerte';
COMMENT ON COLUMN voya.kmscnr IS 'total kms CNR';
COMMENT ON COLUMN voya.etatm IS '0/1 (= 1 si présence de moyens dans DMMV)';
COMMENT ON COLUMN voya.refvoy IS 'référence du voyage';
COMMENT ON COLUMN voya.etatnote IS '0/1 (= 1 si présence de lignes dans fichier NOTE)';
COMMENT ON COLUMN voya.etatmis IS '0/1 (= 1 si ordre de mission éditée)';
COMMENT ON COLUMN voya.etatltg IS '0/1 (= 1 si voyage possède des séquences avec litiges)';
COMMENT ON COLUMN voya.confaff IS 'confirmation affrètement.';
COMMENT ON COLUMN voya.kmsva IS 'kms à vide d''approche';
COMMENT ON COLUMN voya.coutt IS 'Coût de la traction';
COMMENT ON COLUMN voya.fcout IS 'Code de la formule de coût';
COMMENT ON COLUMN voya.tpsva IS 'TPSVA';
COMMENT ON COLUMN voya.chktaxephase IS 'CHKTAXEPHASE';
COMMENT ON COLUMN voya.tpsv IS 'Temps à vide suivant la regle d’attribution des kilométrage à vide';
COMMENT ON COLUMN voya.agce IS 'AGCE';
COMMENT ON COLUMN voya.vtet IS 'Or source du voyage improductif généré dans le planning';
COMMENT ON COLUMN voya_pb.id IS 'Identifiant du problème. Alimenté par le séquenceur SEQ_ID_VOYAPB';
COMMENT ON COLUMN voya_pb.agen IS 'code agent';
COMMENT ON COLUMN voya_pb.voya IS 'Code du voyage auquel le problème est lié';
COMMENT ON COLUMN voya_pb.seqc IS 'Code de la séquence sur laquelle le problème a eu lieu.';
COMMENT ON COLUMN voya_pb.lstv_voya_pb IS 'Type du problème. Les types du problème seront stockés dans la table LSTV avec PREF = VOYA_PB';
COMMENT ON COLUMN voya_pb.description IS 'Description du problème.';
COMMENT ON COLUMN voya_pb.etat IS 'Etat du problème :
0 : non traité (valeur par défaut à l’insertion du problème)
1 : traité/masqué';
COMMENT ON COLUMN voya_pb.code_agen IS 'Code de l’utilisateur qui a mis à jour l’état (ou code de l’utilisateur qui a créé le problème).';
COMMENT ON COLUMN voya_pb.date_maj IS 'Date/heure de mise à jour de l’état (ou date de création)';
COMMENT ON COLUMN voya_rp.voya_rp_id IS 'VOYA_RP_ID';
COMMENT ON COLUMN voya_rp.source_calc IS 'TYPE DE LA LIGNE DE CALCUL';
COMMENT ON COLUMN voya_rp.date_calcul IS 'DATE A LAQUELLE CE CALCUL A ETE EFFECTUE';
COMMENT ON COLUMN voya_rp.mode_calcul IS 'MODE_CALCUL';
COMMENT ON COLUMN voya_rp.voya IS 'VOYAGE CONCERNE';
COMMENT ON COLUMN voya_rp.ottp IS 'PHASE CONCERNEE';
COMMENT ON COLUMN voya_rp.date_voya IS 'DATE OU LE MOYEN A ETE UTILISE';
COMMENT ON COLUMN voya_rp.trac IS 'TRAC';
COMMENT ON COLUMN voya_rp.remq1 IS 'REMQ1';
COMMENT ON COLUMN voya_rp.remq2 IS 'REMQ2';
COMMENT ON COLUMN voya_rp.frnt IS 'FOURNITURE CONCERNEE';
COMMENT ON COLUMN voya_rp.frnt_fami_id IS 'FRNT_FAMI_ID';
COMMENT ON COLUMN voya_rp.taux_rp IS 'TAUX APPLIQUE';
COMMENT ON COLUMN voya_rp.mtht_eur_vte IS 'MTHT_EUR_VTE';
COMMENT ON COLUMN voya_rp.mtht_eur_ach IS 'MTHT_EUR_ACH';
COMMENT ON COLUMN voya_rp.mtht_eur_deb IS 'MTHT_EUR_DEB';
COMMENT ON COLUMN voya_rp.mtht_eur_deb_inj IS 'MTHT_EUR_DEB_INJ';
COMMENT ON COLUMN voya_rp.cout_parc IS 'RECETTE PARC CALCULEE POUR LE COUPLE FOURNITURE-FAMI';
COMMENT ON COLUMN voya_rp.agce_utilisatrice IS 'AGCE_UTILISATRICE';
COMMENT ON COLUMN voya_rp.coef_voya IS 'PRORATA APPLIQUE SUR MONTANTS ACHATS CALCULE SUR LA PHASE PAR RAPPORT AUX PHASES DU VOYAGE';
COMMENT ON COLUMN voya_rp.coef_ortr IS 'PRORATA APPLIQUE SUR MONTANTS VENTES CALCULE SUR LA PHASE PAR RAPPORT AUX PHASES DE LA COMMANDE';
COMMENT ON COLUMN voya_rp.agce_proprietaire IS 'Agence proprietaire du moyen sur lequel s''applique la recette parc';

EXIT
