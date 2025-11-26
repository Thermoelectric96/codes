# -*- coding: utf-8 -*-
# -------------------------------------------------------------
# Bulk Configuration
# -------------------------------------------------------------

# Set up lattice
lattice = Hexagonal(15.8*Angstrom, 20.0*Angstrom)

# Define elements
elements = [Germanium, Germanium, Germanium, Germanium, Germanium, Germanium,
            Germanium, Germanium, Germanium, Germanium, Germanium, Germanium,
            Germanium, Germanium, Germanium, Germanium, Tellurium, Tellurium,
            Tellurium, Tellurium, Tellurium, Tellurium, Tellurium, Tellurium,
            Tellurium, Tellurium, Tellurium, Tellurium, Tellurium, Tellurium,
            Tellurium]

# Define coordinates
fractional_coordinates = [[ 0.083213931574,  0.041942912886,  0.459663596941],
                          [ 0.083142838562,  0.291916605504,  0.459662719593],
                          [ 0.083145919154,  0.541926819965,  0.459861637046],
                          [ 0.083177186396,  0.791935108511,  0.45973258428 ],
                          [ 0.333168670375,  0.041958445492,  0.459674664774],
                          [ 0.333194626917,  0.291946225103,  0.459704252607],
                          [ 0.333182815371,  0.541935318319,  0.459704506394],
                          [ 0.333172323107,  0.791916068804,  0.459746098474],
                          [ 0.583216128872,  0.04189773502 ,  0.459715520382],
                          [ 0.583166174449,  0.291963447561,  0.459741678108],
                          [ 0.583185119191,  0.54194334777 ,  0.459731348813],
                          [ 0.583218845567,  0.791982610062,  0.459686080511],
                          [ 0.833155242941,  0.041972355521,  0.459717133475],
                          [ 0.833226423268,  0.291966867517,  0.459872592094],
                          [ 0.833205837026,  0.541928525583,  0.459833972307],
                          [ 0.833173074019,  0.791904551845,  0.459616821326],
                          [ 0.166437392655,  0.20859206889 ,  0.540178942095],
                          [ 0.166520296716,  0.458519593066,  0.540289383764],
                          [ 0.166529699383,  0.708656806203,  0.540318235771],
                          [ 0.166525685023,  0.958680253024,  0.540215197404],
                          [ 0.416478198401,  0.208552327601,  0.540282785726],
                          [ 0.41657770604 ,  0.708639338233,  0.540232405633],
                          [ 0.416503505743,  0.958642418105,  0.540232682544],
                          [ 0.666515643939,  0.208590641152,  0.540222025878],
                          [ 0.666475897504,  0.458602580392,  0.540314981386],
                          [ 0.666547405064,  0.7086861733  ,  0.540225446248],
                          [ 0.666471460066,  0.958542235537,  0.540279364673],
                          [ 0.916624650473,  0.208603993253,  0.540308428964],
                          [ 0.916508239961,  0.458618787091,  0.540432877022],
                          [ 0.916491709145,  0.70870188249 ,  0.540305559907],
                          [ 0.916529875726,  0.958573644812,  0.5401928287  ]]

# Set up configuration
bulk_configuration = BulkConfiguration(
    bravais_lattice=lattice,
    elements=elements,
    fractional_coordinates=fractional_coordinates
    )

# -------------------------------------------------------------
# Calculator
# -------------------------------------------------------------
k_point_sampling = MonkhorstPackGrid(
    na=2,
    nb=2,
    )
numerical_accuracy_parameters = NumericalAccuracyParameters(
    density_mesh_cutoff=105.0*Hartree,
    k_point_sampling=k_point_sampling,
    )

iteration_control_parameters = IterationControlParameters(
    tolerance=1e-05,
    max_steps=1000,
    )

#----------------------------------------
# Grimme DFTD3
#----------------------------------------
correction_extension = GrimmeDFTD3(
    exchange_correlation=GGA.PBE,
    maximum_neighbour_distance=30.0*Ang,
    include_three_body_term=False,
    )

calculator = LCAOCalculator(
    numerical_accuracy_parameters=numerical_accuracy_parameters,
    iteration_control_parameters=iteration_control_parameters,
    correction_extension=correction_extension,
    )

bulk_configuration.setCalculator(calculator)
nlprint(bulk_configuration)
bulk_configuration.update()
nlsave('0DojoVTe.hdf5', bulk_configuration)

# -------------------------------------------------------------
# Optimize Geometry
# -------------------------------------------------------------
bulk_configuration = OptimizeGeometry(
    bulk_configuration,
    max_forces=0.05*eV/Ang,
    max_steps=1000,
    max_step_length=0.2*Ang,
    disable_stress=True,
    trajectory_filename=None,
    optimizer_method=LBFGS(),
    enable_optimization_stop_file=True,
)
nlsave('0DojoVTe.hdf5', bulk_configuration)
nlprint(bulk_configuration)

# -------------------------------------------------------------
# Bandstructure
# -------------------------------------------------------------
bandstructure = Bandstructure(
    configuration=bulk_configuration,
    route=['M', 'G', 'K', 'M'],
    points_per_segment=20,
    bands_above_fermi_level=All,
    method=Full,
    )
nlsave('0DojoVTe.hdf5', bandstructure)
nlprint(bandstructure)

# -------------------------------------------------------------
# Chemical Potential
# -------------------------------------------------------------
chemical_potential = ChemicalPotential(bulk_configuration)
nlsave('0DojoVTe.hdf5', chemical_potential)
nlprint(chemical_potential)

# -------------------------------------------------------------
# Density Of States
# -------------------------------------------------------------
kpoint_grid = MonkhorstPackGrid(
    na=4,
    nb=4,
    )

density_of_states = DensityOfStates(
    configuration=bulk_configuration,
    kpoints=kpoint_grid,
    energy_zero_parameter=FermiLevel,
    bands_above_fermi_level=All,
    method=Full,
    )

nlsave('0DojoVTe.hdf5', density_of_states)
nlprint(density_of_states)

# -------------------------------------------------------------
# Effective Potential
# -------------------------------------------------------------
effective_potential = EffectivePotential(bulk_configuration)
nlsave('0DojoVTe.hdf5', effective_potential)
nlprint(effective_potential)

# -------------------------------------------------------------
# Electron Difference Density
# -------------------------------------------------------------
electron_difference_density = ElectronDifferenceDensity(bulk_configuration)
nlsave('0DojoVTe.hdf5', electron_difference_density)
nlprint(electron_difference_density)

# -------------------------------------------------------------
# Electron Localization Function
# -------------------------------------------------------------
electron_localization_function = ElectronLocalizationFunction(
    configuration=bulk_configuration,
    )
nlsave('0DojoVTe.hdf5', electron_localization_function)
nlprint(electron_localization_function)

# -------------------------------------------------------------
# Electrostatic Difference Potential
# -------------------------------------------------------------
electrostatic_difference_potential = ElectrostaticDifferencePotential(bulk_configuration)
nlsave('0DojoVTe.hdf5', electrostatic_difference_potential)
nlprint(electrostatic_difference_potential)

# -------------------------------------------------------------
# Electrostatic Potential
# -------------------------------------------------------------
electrostatic_potential = ElectrostaticPotential(bulk_configuration)
nlsave('0DojoVTe.hdf5', electrostatic_potential)
nlprint(electrostatic_potential)

# -------------------------------------------------------------
# Exchange Correlation Potential
# -------------------------------------------------------------
exchange_correlation_potential = ExchangeCorrelationPotential(
    configuration=bulk_configuration,
    )
nlsave('0DojoVTe.hdf5', exchange_correlation_potential)
nlprint(exchange_correlation_potential)

# -------------------------------------------------------------
# Hartree Potential
# -------------------------------------------------------------
hartree_potential = HartreePotential(bulk_configuration)
nlsave('0DojoVTe.hdf5', hartree_potential)

# -------------------------------------------------------------
# Mulliken Population
# -------------------------------------------------------------
mulliken_population = MullikenPopulation(bulk_configuration)
nlsave('0DojoVTe.hdf5', mulliken_population)
nlprint(mulliken_population)

# -------------------------------------------------------------
# Optical Spectrum
# -------------------------------------------------------------
kpoint_grid = MonkhorstPackGrid(
    na=4,
    nb=4,
    )

optical_spectrum = OpticalSpectrum(
    configuration=bulk_configuration,
    kpoints=kpoint_grid,
    energies=numpy.linspace(0, 15, 101)*eV,
    broadening=0.1*eV,
    bands_below_fermi_level=4,
    bands_above_fermi_level=4,
    method=Full,
    )
nlsave('0DojoVTe.hdf5', optical_spectrum)
nlprint(optical_spectrum)

# -------------------------------------------------------------
# Stress
# -------------------------------------------------------------
stress = Stress(bulk_configuration)
nlsave('0DojoVTe.hdf5', stress)
nlprint(stress)

# -------------------------------------------------------------
# Total Energy
# -------------------------------------------------------------
total_energy = TotalEnergy(bulk_configuration)
nlsave('0DojoVTe.hdf5', total_energy)
nlprint(total_energy)
