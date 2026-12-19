import sqlite3,os,pandas as pd,numpy as np,glob,hashlib
from pathlib import Path
if os.path.exists('building.sqlite'):os.remove('building.sqlite')
db=sqlite3.connect('building.sqlite')
def save(name,d):
 d.to_sql(name,db,index=False,if_exists='replace')
def sql(s):db.executescript(s)
B='../photometry/record/'
for name,fn in dict(tracked='records/tracked',roman='records/manifest',velocity_model='records/near',mw_tracers='records/galactic',galaxies='records/group',redshift_survey='records/web',deep='records/deep',spectra='records/JADES',components='records/components',pair_checks='records/unique_pairs',pair_sensitivity='records/pair_sensitivity',warp='records/disk_test',cycle_tests='records/cycle_tests',cycle_predictions='records/cycle_detail',outflows='../photometry/jets',gc_epochs=B+'GC',initial_search=B+'screen',long_search=B+'full_screen',shortlist=B+'shortlist',period_fits=B+'periods',neighborhood=B+'neighbors',pixel_sums=B+'pixels',chemistry='../log/chemistry',gravity='../log/gravity',motion='../log/motion',arc_features='../log/feature',arc_pairs='../log/pair',arc_photometry='../log/contrast',red_screen='../log/red-selection').items():
 d=pd.read_csv(fn+'.csv',dtype={'GaiaVar_nearest':str,'camera_key':str});save(name,d)
sol=pd.DataFrame(__import__('json').load(open('assets/elements')),columns=['a_AU','ecc','inc_deg','mean_lon','peri_lon','node_lon'])
sol['planet']=np.repeat(['Mercury','Venus','Earth-Moon','Mars','Jupiter','Saturn','Uranus','Neptune'],2)
sol['basis']=['J2000','per century']*8;save('orbital_elements',sol)
save('arc_assessment',pd.read_csv('records/arc_interpretation.csv'))
save('arc_frames',pd.read_csv('records/arc_observation.csv'))
epochs=[]
for step,path in [('screen_and_check',B+'comparison.csv'),('test_interleaved',B+'holdout.csv'),('added_interleaved','records/extra.csv'),('october','records/october.csv'),('extended','records/extension.csv')]:
 d=pd.read_csv(path);d['sample']=step;epochs.append(d)
d=pd.concat(epochs,ignore_index=True);assert not d.duplicated(['target','file']).any()
save('light_curves',d)
d=pd.concat([pd.read_csv(p) for p in [B+'colors.csv','records/early.csv']]);save('multiband',d)
sql('''CREATE UNIQUE INDEX frame_key ON roman(name);
CREATE UNIQUE INDEX lid ON light_curves(target,file);
CREATE INDEX specid ON spectra(Unique_ID);
CREATE INDEX skypos ON deep(ra,dec);
CREATE VIEW light_with_sky AS SELECT a.*,s.ra_deg,s.dec_deg,r.band,r.field,r.file AS zip_member FROM light_curves a JOIN tracked s ON a.target=s.target JOIN roman r ON a.file=r.name;
CREATE VIEW deep_chemistry AS SELECT d.*,s.Unique_ID,s.z_Spec_flag,s.ObsDate,s.NIRCam_DR5_ID,CASE WHEN s.O3_5007_4>=5 AND s.HBaB_4861_4>=5 THEN s.R3 END AS R3_5sigma FROM deep d LEFT JOIN spectra s ON s.Unique_ID=d.name;
CREATE VIEW candidate_pairs AS SELECT p.*,a.z_Spec AS z1,b.z_Spec AS z2,a.NIRCam_DR5_ID AS camera1,b.NIRCam_DR5_ID AS camera2 FROM pair_checks p JOIN spectra a ON a.Unique_ID=p.name1 JOIN spectra b ON b.Unique_ID=p.name2 WHERE p.passes=1;''')
save('sources',pd.concat([pd.read_csv('records/'+v+'.csv') for v in ['source_urls','other_sources']]))
for table in 'spirals rotation rotation_summary approaches cross refsdal_images refsdal_flux refsdal_delays refsdal_profile dip_predictions dip_checks dip_refits minima difference'.split():
 save(table if table!='cross' else 'cross_catalog',pd.read_csv('records/'+table+'.csv'))
for k in 'solutions stationary roots fold_scan fold_images fold_points refit39 refit39_cubic'.split():
 save('lens_'+k,pd.read_csv('lens/'+k+'.csv',dtype={'image':str}))
sql('''CREATE UNIQUE INDEX spirals_key ON spirals(name);
CREATE UNIQUE INDEX radius_key ON rotation(name,idx);
CREATE VIEW outer_disk AS SELECT a.name,a.ra,a.dec,a.d,a.Qual,a.errD,a.inc,a.MHI,b.median_outer_gap,b.excess_stress FROM spirals a JOIN rotation_summary b USING(name) WHERE eligible=1;
CREATE VIEW refsdal AS SELECT r.*,i.RA,i.Dec,i.sep_S1,d.z,d.time FROM refsdal_flux r JOIN refsdal_images i USING(Obj) JOIN deep d ON d.name='Refsdal · '||i.Obj;
CREATE VIEW roman_dip_test AS SELECT f.*,s.ra_deg,s.dec_deg FROM dip_refits f JOIN tracked s USING(target);
CREATE VIEW model_test AS SELECT a.*,b.RA,b.Dec,b.detA,b.residual_arcsec FROM lens_stationary a LEFT JOIN lens_roots b USING(model,family,method,root_id);''')
for key in ['images','systems','rays','mass','time_checks','pair_test']:
 save('lens_'+key,pd.read_csv('lens/'+key+'.csv',dtype={k:str for k in ['image','MUL','i','j']}).rename(columns={'E_zmod':'upper_zmod_error','e_zmod':'lower_zmod_error'}))
sql("""CREATE VIEW pair_changes AS SELECT * FROM lens_pair_test WHERE two_image_41_days*two_image_G_days<0;
CREATE VIEW order_changes AS SELECT * FROM lens_time_checks WHERE dt41_days*dtG_days<0;
CREATE VIEW lens_positions AS SELECT a.*,b.CATS41_rms,b.GLAFIC_rms,b.age_Gyr,c.absline,c.emline FROM lens_rays a JOIN lens_systems b USING(family) JOIN lens_images c ON a.image=c.MUL;
CREATE UNIQUE INDEX model_image ON lens_rays(image);""")
for k in "period_sensitivity reference_stars extension_quality period_checks period_samples hosts planets resonances hr_positions hr_flux hr_test hr_robust".split():
 save(k,pd.read_csv('records/'+k+'.csv',dtype={'gaia':str,'cns':str}))
sql("""CREATE UNIQUE INDEX p_name ON planets(pl_name);
CREATE UNIQUE INDEX host_name ON hosts(name);
CREATE INDEX parent_star ON planets(hostname);
CREATE VIEW planetary_neighborhood AS SELECT a.*,b.id AS cns_id,b.name AS cns_name,b.vx,b.vy,b.vz FROM planets a LEFT JOIN velocity_model b ON a.hostname=b.host;
CREATE VIEW direct_imaging AS SELECT h.*,p.pl_name,p.sy_dist,p.st_mass,t.arc_mas,t.line_mas FROM hr_positions h JOIN planets p ON p.pl_name='HR 8799 '||h.planet JOIN hr_test t USING(planet);""")
assert db.execute("SELECT count(*) FROM planetary_neighborhood").fetchone()[0]==6477
assert db.execute("SELECT count(*) FROM direct_imaging").fetchone()[0]==58
for k in 'satellites jpl_vectors jpl_summary gravity_check body_gm laplace gaia_entries gaia_orbits nearby_audit hr_extra hr_scores hr_elements hr_sensitivity hr_inner crab_matches crab_stars remnants motion_sources'.split():
 save(k,pd.read_csv('records/'+k+'.csv',dtype={'source_id':str,'dr3_source_id':str,'cns':str,'nearest_cns':str},low_memory=False))
save('gaia_mass_solutions',pd.read_csv('motion/nss_masses.csv',dtype={'source_id':str},low_memory=False))
sql("""CREATE UNIQUE INDEX gid ON gaia_entries(gaia_candidate_id);
CREATE INDEX byhost ON gaia_entries(archive_host);
CREATE UNIQUE INDEX when_moon ON jpl_vectors(code,jd_tdb);
CREATE VIEW moon_positions AS SELECT a.*,s.moon,s.planet,s.radius_km,s.surface_mps2,s.species FROM jpl_vectors a JOIN satellites s USING(code) WHERE s.primary_epoch=1;
CREATE VIEW host_connections AS SELECT g.gaia_candidate_id,g.source_id,g.dr3_source_id,g.cns,g.archive_host,g.period,g.pc,h.number AS archive_entries,n.name AS local_name FROM gaia_entries g LEFT JOIN hosts h ON g.archive_host=h.name LEFT JOIN velocity_model n ON g.cns=n.id;
CREATE VIEW orbit_evidence AS SELECT g.gaia_candidate_id,g.known_system,g.archive_host,g.local,g.gaia_confirmed_id,o.* FROM gaia_entries g JOIN gaia_orbits o USING(gaia_candidate_id);
""")
for table,n in [('moon_positions',8652),('host_connections',9595),('gaia_entries',9595),('hr_scores',27)]:
 assert db.execute('SELECT COUNT(*) FROM '+table).fetchone()[0]==n,table
for k in 'detector_products detector_matches dq_check spiral_frames spiral_peaks spiral_nir spiral_compare sky_tracks sky_passages track_source horizons_jupiter jupiter_bounds qso_pixels qso_reductions cross_sources'.split():
 save(k,pd.read_csv('records/'+k+'.csv'))
sql('''
CREATE UNIQUE INDEX sky_track_time ON sky_tracks(body,day);
CREATE INDEX sky_source ON sky_passages(family,name);
CREATE UNIQUE INDEX gal_peak ON spiral_peaks(peak,fwhm,dx,dy);
CREATE UNIQUE INDEX det_input ON detector_products(frame,j);
CREATE VIEW passage_depth AS SELECT a.*,d.z,d.time AS lookback_gyr FROM sky_passages a JOIN deep d ON a.name=d.name WHERE a.family='deep';
CREATE VIEW detector_evidence AS SELECT d.*,p.product,p.start,p.detector FROM detector_matches d JOIN detector_products p USING(frame,j);
CREATE VIEW m74_controls AS SELECT a.peak,a.fwhm,a.fold AS central_fold,b.dx,b.dy,b.fold AS offset_fold FROM spiral_compare a JOIN spiral_peaks b USING(peak,fwhm) WHERE (b.dx<>0 OR b.dy<>0) AND a.valid=1 AND b.valid=1;
CREATE VIEW jupiter_sightline AS SELECT a.*,b.model,b.start_min,b.closest_min,b.end_min FROM passage_depth a CROSS JOIN jupiter_bounds b WHERE a.name='SDSS J114356.35+025954.7' AND a.body='Jupiter';
''')
for k in 'halo_objects halo_frame halo_sources halo_flights halo_crossings halo_samples transit_geometry shadow_angles pandora_width matched_pairs matched_frames response_stars roman_repeat12 repeat_weights repeat_residual coadd_pixels coadd_overlap repeat_mask repeat_control center_trials'.split():
 save(k,pd.read_csv('records/'+k+'.csv'))
sql('''
CREATE UNIQUE INDEX gc_key ON halo_objects(key);
CREATE UNIQUE INDEX gc_trial ON halo_flights(key,halo);
CREATE VIEW cluster_orbits AS SELECT g.*,t.halo,t.prev,t.next,t.rmin,t.rmax,t.step_miss_kpc,t.drift,t.safe,f.residual_kms FROM halo_objects g JOIN halo_flights t USING(key) JOIN halo_frame f USING(key);
CREATE VIEW matched_sky AS SELECT x.*,s.angle,s.zl,s.zs,s.delta_gyr FROM matched_pairs x JOIN sight_pairs s USING(front,back);
CREATE VIEW shadow_systems AS SELECT x.*,s.GM,s.species,s.days FROM shadow_angles x JOIN satellites s USING(code) WHERE s.primary_epoch=1;
CREATE VIEW transit_sky AS SELECT g.*,p.ra,p.dec,p.cns_name,p.disc_year FROM transit_geometry g JOIN planetary_neighborhood p USING(pl_name);
''')
for k in 'pair_pixels pair_colors angular_scale sight_pairs mosaic_links mosaic_frames mosaic_apertures line_centers line_slits line_windows line_robustness line_traces line_frames'.split():
 save(k,pd.read_csv('records/'+k+'.csv'))
sql("""
CREATE UNIQUE INDEX window_key ON line_windows(Unique_ID,pixels,nod);
CREATE UNIQUE INDEX plate_key ON mosaic_apertures(name,band_date,radius_as);
CREATE VIEW spectrum_windows AS SELECT a.*,b.ra,b.dec,b.d,b.time,s.ha_row,s.o3_row,s.hb_row FROM line_windows a JOIN deep b ON b.name=a.Unique_ID JOIN line_slits s USING(Unique_ID,nod);
CREATE VIEW projected_pairs AS SELECT p.*,l.Id_COSMOS25 AS front_id,s.Id_COSMOS25 AS back_id,l.photoz AS front_photoz,s.photoz AS back_photoz,l.survey AS front_survey,s.survey AS back_survey FROM sight_pairs p JOIN cosmos_depth l ON p.front=l.name JOIN cosmos_depth s ON p.back=s.name;
CREATE VIEW aperture_sky AS SELECT a.*,b.w_ra,b.w_dec,b.time,b.Id_COSMOS25,b.survey,f.name AS product,f.date,f.url,f.sha256 FROM mosaic_apertures a JOIN cosmos_depth b USING(name) LEFT JOIN mosaic_frames f USING(frame);
""")
for k in 'light_sphere in_flight repeat_frames repeat_pixels repeat_test repeat_refs aperture_test aperture_refs native_pixels native_motion native_checks native_controls detector_flux exposure_test orbit_energy dwarf_relation emission_clock spectral_audit spectral_ranges'.split():
 save(k,pd.read_csv('records/'+k+'.csv'))
sql('''
CREATE VIEW host_flight AS SELECT p.*,v.flight_yr,v.turns,v.lower_turns,v.upper_turns,v.span FROM system_physics p JOIN in_flight v USING(pl_name);
CREATE VIEW trajectory_test AS SELECT t.*,f.ra,f.dec,f.mu,a.product AS start_image,b.product AS end_image FROM repeat_test t JOIN track_fit f USING(label) JOIN repeat_frames a ON t.first=a.frame JOIN repeat_frames b ON t.last=b.frame;
CREATE VIEW light_check AS SELECT t.*,f.ra,f.dec,c.mosaic,c.median FROM detector_flux t JOIN track_fit f USING(label) JOIN exposure_test c ON c.label=t.label AND c.ap=40;
CREATE VIEW energy_map AS SELECT e.*,p.sy_dist,p.ra,p.dec,p.pl_orbeccenlim FROM orbit_energy e LEFT JOIN planets p ON p.pl_name=e.pl_name;
CREATE VIEW gravity_context AS SELECT d.*,l.ra,l.dec,l.d FROM dwarf_relation d JOIN lvdb l USING(key);
CREATE VIEW hydrogen_map AS SELECT s.*,d.ra,d.dec,d.d,d.time FROM spectral_audit s JOIN deep d ON d.name=s.Unique_ID;
''')
for k in 'beam_sources beam_frames beam_centroids jet_frames jet_angles jet_contrast field_motion old_frames old_positions old_references track_fit track_history track_forecast track_epoch track_ids track_scenarios track_flux track_controls compact_controls moon_tide tidal_series dispersion_gravity'.split():
 save(k,pd.read_csv('records/'+k+'.csv',dtype={'source_id':str}))
sql('''
CREATE UNIQUE INDEX wfi_target ON field_motion(label);
CREATE UNIQUE INDEX beam_key ON beam_centroids(name);
CREATE VIEW motion_chain AS SELECT a.*,b.night,b.product,b.east,b.north,b.omitted_error,i.ref_id AS classic_id,i.stellar_flag FROM track_fit a JOIN track_history b USING(label) JOIN track_ids i ON a.label=i.label AND i.closest AND i.survey='cosmos2020c';
CREATE VIEW motion_visits AS SELECT e.*,r.original_sha256,r.download,t.pm_e,t.pm_n FROM track_epoch e JOIN track_fit t USING(label) JOIN roman r ON e.file=r.name;
CREATE VIEW resolved_fields AS SELECT c.*,b.F150W_peaks,b.F277W_peaks,b.aligned_two,b.F150W_gap,b.F277W_gap,b.F150W_frame,b.F277W_frame,b.F158_frame,b.F106_frame FROM cosmic_positions c JOIN beam_centroids b USING(name);
CREATE VIEW jet_context AS SELECT j.*,c.w_label,c.w_obs,c.f770w,c.f1130w,c.f1280w,c.f1800w,c.source_id FROM jet_contrast j LEFT JOIN cliff_evidence c ON c.seq=j.near_seq;
CREATE VIEW moon_forcing AS SELECT t.*,m.moon,m.planet,m.gradient_ms2,s.species,v.x,v.y,v.z FROM tidal_series t JOIN moon_tide m USING(code) JOIN satellites s ON s.code=t.code AND s.primary_epoch=1 JOIN jpl_vectors v ON v.code=t.code AND v.jd_tdb=t.jd_tdb;
CREATE VIEW dispersion_members AS SELECT d.*,l.ra,l.dec,l.host,l.d,l.metallicity,l.ref_vlos,l.ref_structure FROM dispersion_gravity d JOIN lvdb l USING(key);
''')
for k in 'scale_laws field_sensitivity cosmos_controls sky_images image_checks orion_astrometry lmc_astrometry orion_flow orion_geometry cosmos_matches cosmos_depth cosmos_epochs cosmos_surveys cliff_sources cliff_context match_controls rotation_inference planet_light nebular_lines'.split():
 save(k,pd.read_csv('records/'+k+'.csv',dtype={'source_id':str,'id':str}))
sql('''
CREATE UNIQUE INDEX sky_name ON cosmos_depth(name);
CREATE UNIQUE INDEX sky_seq ON cliff_sources(seq);
CREATE INDEX repid ON cosmos_epochs(name);
CREATE VIEW cosmic_positions AS SELECT name,ra,dec,z,d,time,l,b,'deep' AS source_table FROM deep UNION ALL SELECT name,ra,dec,z,d,time,l,b,'cosmos_depth' FROM cosmos_depth;
CREATE VIEW cosmic_observations AS SELECT c.name,c.z,c.d,c.time,c.Id_COSMOS25,c.Id_specz,c.Confidence_level,c.webb_arcsec,c.sep AS spec_arcsec,s.credit,r.name AS product,r.band,r.time AS utc,e.label,e.ra,e.dec,e.snr,e.sep AS repeat_arcsec FROM cosmos_depth c JOIN cosmos_epochs e USING(name) JOIN roman r ON e.file=r.name LEFT JOIN cosmos_surveys s ON s.survey=c.survey;
CREATE VIEW deep_emission AS SELECT d.*,b.* FROM deep_chemistry d JOIN nebular_lines b USING(Unique_ID);
CREATE VIEW system_physics AS SELECT p.*,a.flux_a,a.flux_peri,a.flux_apo,a.a_star_ms2,a.blackbody_a_K,g.source_id,g.rv_flag FROM planetary_neighborhood p JOIN planet_light a USING(pl_name) LEFT JOIN near_motion g ON p.cns_id=g.id;
CREATE VIEW disk_gravity AS SELECT r.*,p.*,g.d,g.ra,g.dec,g.MHI FROM rotation r JOIN rotation_inference p USING(name,idx) JOIN spirals g USING(name);
CREATE VIEW time_astrometry AS SELECT l.*,a.source_id,a.pmra,a.pmdec,a.parallax,a.parallax_error,a.ruwe FROM light_with_sky l JOIN lmc_astrometry a USING(target);
CREATE VIEW cliff_evidence AS SELECT c.*,r.name AS product,r.time AS utc,j.published_PA_deg AS nearest_mho_pa FROM cliff_sources c LEFT JOIN roman r ON r.rowid=c.w_obs+1 LEFT JOIN outflows j ON j.MHO=c.mho;
CREATE VIEW sky_evidence AS
 SELECT 'COSMOS foreground' AS family,'WFI 413 / '||label AS object_id,ra,dec,NULL AS distance,'direction · unknown depth' AS convention,'motion_chain' AS detail FROM track_fit
 UNION ALL SELECT 'dwarf galaxy',key,ra,dec,d,'kpc · LVDB','dispersion_members' FROM dispersion_members
 UNION ALL SELECT 'Solar System' AS family,planet AS object_id,NULL AS ra,NULL AS dec,NULL AS distance,'dynamic · JPL model' AS convention,'jpl_physics' AS detail FROM jpl_physics
 UNION ALL SELECT 'moons',moon,NULL,NULL,a_km,'km · planet semimajor axis','satellites' FROM satellites WHERE primary_epoch=1
 UNION ALL SELECT 'minor bodies',full_name,NULL,NULL,a,'AU · semimajor axis','minor_orbits' FROM minor_orbits
 UNION ALL SELECT 'lensed sightline',image,ra,dec,NULL,'angular · image plane','lens_positions' FROM lens_positions
 UNION ALL SELECT 'Type Ia',name,ra,dec,dL_mpc,'Mpc · luminosity','pantheon_events' FROM pantheon_events
 UNION ALL
 SELECT 'planet' AS family,pl_name AS object_id,ra,dec,sy_dist AS distance,'pc · host' AS convention,'system_physics' AS detail FROM system_physics
 UNION ALL SELECT 'nearby',name,ra,dec,d,'pc','near_motion' FROM near_motion
 UNION ALL SELECT 'Milky Way',name,ra,dec,d,'kpc','mw_tracers' FROM mw_tracers
 UNION ALL SELECT 'Orion',source_id,ra,dec,pc,'pc · parallax screen','orion_astrometry' FROM orion_astrometry
 UNION ALL SELECT 'Carina',CAST(seq AS text),ra,dec,pc,'pc · parallax screen','cliff_evidence' FROM cliff_sources
 UNION ALL SELECT 'LMC direction',CAST(target AS text),ra_deg,dec_deg,NULL,'angular','tracked' FROM tracked
 UNION ALL SELECT 'Local Group',name,ra,dec,d,'kpc','galaxies' FROM galaxies
 UNION ALL SELECT 'rotation',name,ra,dec,d,'Mpc','spirals' FROM spirals
 UNION ALL SELECT 'redshift survey',name,ra,dec,d,'Mpc · comoving','redshift_survey' FROM redshift_survey
 UNION ALL SELECT 'deep',name,ra,dec,d,'Gpc · comoving',source_table FROM cosmic_positions;
''')
for k in 'accel pair_orbits pair_directions pair_ephemeris pair_images rv_checks rv_orbits spike_tests depth_sensitivity depth_family'.split():
 save(k,pd.read_csv('records/'+k+'.csv',dtype={'source_id':str,'Gaia':str}).rename(columns={'D':'dec2000','R':'ra2000'}))
for k in 'near_motion encounter_check plate_sources plate_centers plate_baselines plate_registration solar_test_frames solar_test_scores solar_test_spots solar_sources core_tests'.split():
 save(k,pd.read_csv('records/'+k+'.csv',dtype={'source_id':str}))
sql('''
CREATE VIEW binary_evidence AS SELECT a.*,s.source_id,s.host,s.rv_flag,d.chi2,d.angle4,d.d4norm,d.flags FROM pair_orbits a JOIN near_motion s USING(id) JOIN pair_directions d USING(id);
CREATE VIEW motion_conflicts AS SELECT a.*,b.solution_type,b.period,b.period_error,b.eccentricity,b.linked FROM rv_checks a LEFT JOIN rv_orbits b USING(id,source_id);
CREATE VIEW nearby_acceleration AS SELECT a.*,s.name,s.d,s.host,s.rv_flag,s.rv FROM accel a JOIN near_motion s ON a.id=s.id AND a.Gaia=s.source_id;
CREATE UNIQUE INDEX near_star ON near_motion(id);
CREATE VIEW motion_plates AS SELECT b.*,s.name,s.source_id,s.rv,s.pm,s.light_shift_as,s.min_pc,s.approach_yr FROM plate_baselines b JOIN near_motion s USING(id);
CREATE VIEW sun_checks AS SELECT b.*,s.status AS original_status,s.miss AS original_nearest,c.url,c.sha256 FROM core_tests b JOIN solar_sources c USING(stamp,scale) LEFT JOIN (SELECT * FROM solar_test_scores WHERE cut=0.62) s USING(stamp,track);
''')
for k in 'solar_prediction solar_frames spot_centers spot_tracks spot_rates ring_fits ring_ridges ring_blocks lmc_angles minor_orbits size_control kirkwood pantheon_rows pantheon_events pantheon_controls sibling_tests sibling_cov host_plates'.split():
 save(k,pd.read_csv('records/'+k+'.csv',dtype={'CID':str}))
sql('''CREATE VIEW spot_observations AS SELECT t.*,f.file,f.observed,f.center_s FROM spot_tracks t JOIN solar_frames f USING(stamp);
CREATE UNIQUE INDEX spkid_key ON minor_orbits(spkid);
CREATE UNIQUE INDEX event_key ON pantheon_events(event);
CREATE VIEW host_links AS SELECT p.*,g.cz,g.mag,g.d AS host_comoving_mpc FROM pantheon_events p JOIN redshift_survey g ON p.candidate=g.name;
CREATE VIEW stellar_field_links AS SELECT a.*,t.amp_mag,t.OGLE_nearest FROM lmc_angles a JOIN tracked t USING(target);
CREATE VIEW sibling_locations AS SELECT s.*,p.aliases,p.mu,p.n_obs FROM host_plates s JOIN pantheon_events p USING(event);''')
for k in 'pair_contrast lvdb andromeda_markers andromeda_trials m31_pairs wasp39_webb wasp39_windows jpl_physics'.split():
 save(k,pd.read_csv('records/'+k+'.csv'))
for k in "gas_gaia gas_gaia_shifts line_spectra line_fits line_sources sn_inputs sn_refs sn_checks sn_summary sn_wings gas_catalog gas_match gas_shifts gas_sources gas_test nebula_peaks nebula_test jupiter_sites earth_vectors site_tracks".split():save(k,pd.read_csv('records/'+k+'.csv'))
sql("""
CREATE UNIQUE INDEX nebula_id ON gas_catalog(SOURCE_ID);
CREATE VIEW velocity_audit AS SELECT g.SOURCE_ID,g.HA6562_VEL,g.NII6583_VEL,g.OIII5006_VEL,g.local_v,g.deltaN,g.deltaLocal,s.arcsec,s.source_id AS gaia_id FROM gas_catalog g LEFT JOIN gas_gaia s ON g.SOURCE_ID=s.nebula WHERE g.clean=1 AND g.HA6562_FLUX>5*g.HA6562_FLUX_ERR AND g.NII6583_FLUX>5*g.NII6583_FLUX_ERR;
CREATE VIEW dust_and_gas AS SELECT p.*,n.SOURCE_ID,n.HA6562_VEL,n.HA6562_VEL_ERR,n.LOGU,n.MET_SCAL,n.AV,n.sf,m.sep,m.next_sep FROM spiral_compare p JOIN gas_match m USING(peak) JOIN gas_catalog n ON n.SOURCE_ID=m.source_id;
CREATE VIEW sn_epoch AS SELECT a.utc,a.url,a.sha256,b.* FROM sn_inputs a JOIN sn_wings b USING(frame);
CREATE VIEW jupiter_local AS SELECT t.*,s.lon,s.lat,s.km,h.utc,h.sep AS geocentric_arcsec FROM site_tracks t JOIN jupiter_sites s USING(site) JOIN horizons_jupiter h ON h.rowid=t.minute+1;
""")
for k in "volume n300_depth wfi_catalog wfi_source wfi_frames roman_pairs roman_offset n300_images n300_offsets n300_gaps optical_test optical_stars optical_controls ifu_flux ifu_band ifu_bins ifu_frames ulx_flux ulx_compare red_webb light_ruler ring_data ring_test mir_match mir_control optical_stress optical_match optical_shift".split():save(k,pd.read_csv('records/'+k+'.csv'))
sql("""
CREATE UNIQUE INDEX roman_pairs_key ON roman_pairs(id);
CREATE INDEX mir_key ON mir_match(id);
CREATE VIEW red_sources AS SELECT p.*,w.ujy,w.peak_sep,m.catalog,m.record,m.sep AS catalog_offset,m.prediction FROM roman_pairs p JOIN red_webb w USING(id) LEFT JOIN mir_match m USING(id);
CREATE VIEW local_tides AS SELECT a.Name,a.Dist,b.Name AS tidal_neighbor,a.main_sep,n.Name AS nearest,a.near_sep,a.lv_key,a.lv_mpc FROM volume a LEFT JOIN volume b ON b."index"=a.main_id LEFT JOIN volume n ON n."index"=a.near_id;
CREATE VIEW rotation_environment AS SELECT v.Name,v.Dist,v.Ti1,v.MD,v.MHI,r.idx,r.radius_kpc,r.speed_kms,r.residual_fraction,r.usable FROM volume v JOIN rotation r ON v.Name=r.name;
CREATE VIEW ulx_history AS SELECT a.*,b.covered,b.u22 AS webb_2024_microjy FROM ulx_flux a JOIN ulx_compare b USING(band);
""")
for k in "single_frames single_flux single_test earlier_frames earlier_flux disk_roman disk_webb disk_register disk_trace disk_sample disk_absorption disk_radial disk_peaks flybys flyby_errors tour".split():save(k,pd.read_csv('records/'+k+'.csv'))
sql("""
CREATE VIEW optical_history AS SELECT a.*,m.roman_id,m.sep_arcsec,b.band,b.n,b.ratio,b.low,b.high FROM earlier_flux a JOIN optical_match m USING(rank) JOIN single_test b USING(rank);
CREATE VIEW native_exposures AS SELECT a.*,b.mjd,b.utc,b.seconds,b.url FROM single_flux a JOIN single_frames b USING(id);
CREATE VIEW encounters_3d AS SELECT a.*,x.name AS first_star,y.name AS second_star,e.au50 AS median_gaia_au,e.au5,e.au95 FROM flybys a JOIN near_motion x ON a.a=x.id JOIN near_motion y ON a.b=y.id LEFT JOIN flyby_errors e USING(a,b);
CREATE VIEW planet_encounters AS SELECT f.a,f.b,f.years,f.au,p.pl_name,p.pl_orbsmax FROM flybys f JOIN planets p ON p.hostname=f.host OR p.hostname=f.other;
""")
for k in "bar_inputs bar_profiles bar_peaks bar_summary cluster_quarters cluster_events cluster_phase cluster_signal cluster_neighbors cluster_roman cluster_stamps cluster_blends cluster_relative flyby_tides cluster_history".split():save(k,pd.read_csv('records/'+k+'.csv'))
sql("""
CREATE VIEW encounter_dynamics AS SELECT f.*,t.min_au,t.shift_au,t.shift_yr,t.weak,t.strong,t.step_au,t.rv_span,t.focus_1sun FROM encounters_3d f JOIN flyby_tides t USING(a,b);
CREATE VIEW host_fields AS SELECT q.*,m.date,m.url,p.pl_name,p.pl_orbper,p.pl_trandur,p.sy_dist,e.ppm AS measured_ppm FROM cluster_blends q JOIN cluster_roman m USING(file) JOIN planets p ON p.hostname=q.host JOIN cluster_signal e ON e.host=q.host AND e.phase=0;
CREATE VIEW orion_layers AS SELECT *,390*gap_aromatic AS aromatic_au,390*gap_h212 AS h212_au,390*gap_h470 AS h470_au FROM bar_summary WHERE reliable=1;
""")
for k in "rock_light rock_checks light_layers ps_inputs ps_ring_checks target_inputs target_test target_summary ring_cells ring_rotations ring_velocity ring_spectra ring_sources".split():save(k,pd.read_csv('records/'+k+'.csv'))
sql("""
CREATE INDEX sky_delay ON light_layers(seconds);
CREATE VIEW light_orbits AS SELECT l.*,m.a,m.e,m.diameter,h.offset_as,h.lag_error_s FROM light_layers l JOIN minor_orbits m ON m.spkid=l.idx LEFT JOIN rock_checks h ON h.spkid=m.spkid WHERE l.source='rock';
CREATE VIEW transit_quarters AS SELECT r.*,i.url,p.pl_name,p.pl_orbper FROM target_test r JOIN target_inputs i USING(host,quarter) JOIN planets p ON p.hostname=r.host;
CREATE VIEW inner_disk AS SELECT r.*,v.velocity,v.pc,v.period_myr,v.equiv_msun FROM ring_cells r JOIN ring_velocity v USING(radius) WHERE abs(v.inc-23.2)<0.01 AND v.sectors=24;
""")
for k in "nucleus_peaks nucleus_links nucleus_frames nucleus_fits nucleus_epoch nucleus_motion center_planes cloud_stars cloud_frames cloud_catalogs cloud_controls cloud_native native_positions cloud_change apsides band_lines band_windows center_fields".split():save(k,pd.read_csv("records/"+k+".csv"))
sql("""
CREATE VIEW sky_and_center AS SELECT * FROM light_layers UNION ALL SELECT name,zone,ra,dec,pow(10,lt),pow(10,lp),source,idx,l,b FROM center_fields;
CREATE VIEW cloud_watch AS SELECT a.id,b.ra,b.dec,b.nearest,b.separation_as,a.depth,c.filter,c.median,c.min,c.max,c.percent FROM cloud_stars a JOIN cloud_catalogs b USING(id) JOIN cloud_change c USING(id) WHERE b.survey='vvv';
CREATE VIEW nucleus_evidence AS SELECT a.track,a.east,a.north,a.diff,a.held,b.product,p.ref_x,p.ref_y,c.date,c.url FROM nucleus_motion a JOIN nucleus_links b USING(track) JOIN nucleus_peaks p USING(product,peak) JOIN center_planes c ON c.key=b.product WHERE a.keep AND b.band='f182m';
CREATE VIEW band_light AS SELECT b.*,d.ra,d.dec,d.l,d.b FROM band_lines b JOIN deep d ON b.target=d.name;
CREATE VIEW planetary_apsides AS SELECT a.*,p.ra,p.dec,p.sy_dist,p.pl_orbsmax_reflink FROM apsides a JOIN planets p ON a.name=p.pl_name;
""")
for k in "cluster_images cluster_registry cluster_matches cluster_vectors roman_repeats roman_ties roman_drift wfi_native wfi_trends m31_inputs m31_sensitivity io_clock io_shadow des_duration des_models cluster_sightlines".split():save(k,pd.read_csv("records/"+k+".csv"))
for k in "pulsar_motion perspective acoustic visitor_passes visitor_chemistry sky_links brick_frames brick_stars brick_tests brick_peaks brick_offsets webb_neighbors webb_revisit blend_fits blend_checks".split():save(k,pd.read_csv('records/'+k+'.csv'))
for k in ['sides','depth']:save('perspective_'+k,pd.read_csv('vault21/'+k+'.csv'))
sql("""
CREATE VIEW visitor_sky AS SELECT a.*,b.name,b.ra,b.dec,b.seconds FROM visitor_passes a JOIN sky_links b ON b.source='visitor' AND substr(b.name,1,2)=a.object;
CREATE VIEW pulsar_sky AS SELECT a.*,b.seconds FROM pulsar_motion a JOIN sky_links b USING(name) WHERE b.source='pulsar';
CREATE VIEW brick_check AS SELECT a.id,b.ra,b.dec,b.cof,b.wff,a.start,a.end,a.offset_arcsec FROM brick_offsets a JOIN brick_stars b USING(id);
CREATE VIEW satellite_test AS SELECT p.*,l.ref_distance,l.vlos_systemic_em,l.vlos_systemic_ep FROM perspective p JOIN lvdb l USING(key);
CREATE VIEW wfi_models AS SELECT a.*,w.percent AS aperture_change FROM blend_checks a JOIN wfi_trends w ON w.id=452 AND w.band=a.band AND a.early=w.chip WHERE a.late=2;
CREATE VIEW ruler_clocks AS SELECT a.z AS bin,a.kind,b.cid,b.z,b.width,b.gyr FROM acoustic a JOIN des_duration b ON abs(b.z-a.z)<.025;
""")
for k in "probe_links probe_daily probe_times probe_near edge_tests brick_visits brick_measures brick_repeat brick_native brick_retest brick_profile brick_profile_checks shock_ring shock_test shock_sectors shock_images shock_controls shock_scale wave_catalog wave_strain wave_lags radio_bursts radio_pulsars signal_links brick_phase brick_fine brick_components brick_core brick_shift brick_shift_limits brick_ramp brick_ties brick_survey brick_survey_neighbors".split():save(k,pd.read_csv('records/'+k+'.csv',dtype={'source_id':str}))
sql("""
CREATE VIEW probe_sky AS SELECT a.*,b.ra,b.dec,b.seconds FROM probe_near a JOIN signal_links b ON b.name=a.craft AND b.source='probe';
CREATE VIEW radio_spin AS SELECT a.*,p.ms,p.pct,p.ra,p.dec FROM radio_pulsars a JOIN pulsar_motion p USING(name);
CREATE VIEW repeat_core AS SELECT a.*,s.ra,s.dec,s.cof,p.corrected AS phase_wide FROM brick_core a JOIN brick_stars s USING(id) JOIN brick_phase p ON p.id=a.id AND p.band=a.band AND p.chip=a.chip AND p.late=a.late AND p.method='wide';
CREATE VIEW repeat_stars AS SELECT b.ra,b.dec,b.cof,a.*,r.percent FROM brick_retest a JOIN brick_stars b USING(id) LEFT JOIN brick_repeat r USING(id,band,chip);
CREATE VIEW ring_evidence AS SELECT r.*,s.ratio,s.adjusted FROM shock_ring r JOIN shock_scale s USING(band,visit) WHERE r.blur=.55 AND s.aperture='large';
CREATE VIEW burst_sky AS SELECT b.*,s.seconds FROM radio_bursts b JOIN signal_links s ON s.source='burst' AND b.Name=s.name;
CREATE VIEW wave_mass AS SELECT * FROM wave_catalog WHERE m1 IS NOT NULL AND m2 IS NOT NULL AND chirp IS NOT NULL AND redshift IS NOT NULL AND mpc IS NOT NULL;
""")
sql("""
CREATE VIEW time_atlas AS SELECT * FROM sky_and_center UNION ALL SELECT * FROM cluster_sightlines UNION ALL SELECT 'DES '||cid,6,ra,dec,gyr*3.15576e16,mpc*1e6,'des',cid,l,b FROM des_duration UNION ALL SELECT * FROM sky_links UNION ALL SELECT * FROM signal_links;
CREATE VIEW wfi_watch AS SELECT d.*,a.mag AS native_mag,a.percent AS native_pct,a.scatter AS native_mad,c.ra,c.dec,b.depth FROM roman_drift d LEFT JOIN wfi_trends a USING(id,band,chip) JOIN cloud_catalogs c USING(id) JOIN cloud_stars b USING(id) WHERE c.survey='vvv';
CREATE VIEW hst_webb AS SELECT a.Name,a.field,a.test,a.rank,a.err,a.pmRA,a.pmDE,a.east_fit,a.north_fit,m.key,m.residual_mas,p.url,p.date FROM cluster_vectors a JOIN cluster_matches m ON m.Name=a.Name JOIN cluster_images p ON p.key=m.key WHERE a.use;
CREATE VIEW io_residual AS SELECT * FROM io_clock ORDER BY abs(residual_ms) DESC;
CREATE VIEW crossing_mass AS SELECT m.*,t.low,t.median,t.high FROM m31_inputs m JOIN m31_sensitivity t USING(sample,halo) WHERE m.distance=761 AND t.quantity='minimum_mass';
""")
save('spectrum_index',pd.read_csv('vista/spectralist.csv'))
sql('''CREATE UNIQUE INDEX dwarf_key ON lvdb(key);
CREATE INDEX spectrum_planet ON spectrum_index(pl_name);
CREATE VIEW spectra_by_planet AS SELECT s.*,p.hostname,p.sy_dist,p.st_mass FROM spectrum_index s LEFT JOIN planets p USING(pl_name);
CREATE VIEW group_crosswalk AS SELECT a.key,a.name,a.d,a.old_name,a.match_arcsec,b.d AS previous_kpc FROM lvdb a JOIN galaxies b ON a.old_name=b.name;
CREATE VIEW m31_members AS SELECT * FROM lvdb WHERE anchor=1;''')
for q in ['SELECT count(*) FROM lens_positions','SELECT count(*) FROM order_changes','SELECT count(*) FROM deep_chemistry','SELECT count(*) FROM candidate_pairs','SELECT count(*) FROM light_with_sky','SELECT count(*) FROM light_curves','SELECT count(*) FROM light_curves l LEFT JOIN roman r ON l.file=r.name WHERE r.name is NULL','SELECT count(distinct target) FROM light_curves','PRAGMA integrity_check']:
 print(q,db.execute(q).fetchall())
print(db.execute("SELECT target,count(*) FROM light_curves WHERE target in (20186,11969) group by target").fetchall())
for v in 'jupiter_sightline passage_depth detector_evidence m74_controls cluster_orbits matched_sky shadow_systems transit_sky spectrum_windows projected_pairs aperture_sky host_flight trajectory_test light_check energy_map gravity_context hydrogen_map motion_chain motion_visits resolved_fields jet_context moon_forcing dispersion_members sky_evidence cosmic_positions cosmic_observations deep_emission system_physics disk_gravity time_astrometry cliff_evidence'.split():print(v,db.execute('SELECT COUNT(*) FROM '+v).fetchone())
db.commit();db.close()

os.replace('building.sqlite','sky.sqlite')
