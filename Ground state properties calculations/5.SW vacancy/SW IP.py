# %% BulkConfiguration_1 (35)

# Set up lattice
lattice = Hexagonal(15.8*Angstrom, 20.0*Angstrom)

# Define elements
elements = [Germanium, Germanium, Germanium, Germanium, Germanium, Germanium,
            Germanium, Germanium, Germanium, Germanium, Germanium, Germanium,
            Germanium, Germanium, Germanium, Germanium, Tellurium, Tellurium,
            Tellurium, Tellurium, Tellurium, Tellurium, Tellurium, Tellurium,
            Tellurium, Tellurium, Tellurium, Tellurium, Tellurium, Tellurium,
            Tellurium, Tellurium]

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
                          [ 0.499853225444,  0.572450098619,  0.459731348813],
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
                          [ 0.499847266274,  0.428106884381,  0.540303647159],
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
bulkconfiguration_1_35 = BulkConfiguration(
    bravais_lattice=lattice,
    elements=elements,
    fractional_coordinates=fractional_coordinates
    )
nlsave('VSWGT.hdf5', bulkconfiguration_1_35)


# %% Set LCAOCalculator

# %% LCAOCalculator

#----------------------------------------
# Exchange-Correlation
#----------------------------------------
exchange_correlation = GGA.PBE

correction_extension = GrimmeDFTD3(
    exchange_correlation=exchange_correlation
)

k_point_sampling = MonkhorstPackGrid(
    na=2,
    nb=2,
    nc=1
)

numerical_accuracy_parameters = NumericalAccuracyParameters(
    density_mesh_cutoff=105.0*Hartree,
    k_point_sampling=k_point_sampling
)

iteration_control_parameters = IterationControlParameters(
    tolerance=1e-06,
    max_steps=1000
)

checkpoint_handler = NoCheckpointHandler

calculator = LCAOCalculator(
    exchange_correlation=exchange_correlation,
    numerical_accuracy_parameters=numerical_accuracy_parameters,
    iteration_control_parameters=iteration_control_parameters,
    checkpoint_handler=checkpoint_handler,
    correction_extension=correction_extension
)

nlsave('VSWGT.hdf5', calculator)


# %% Set Calculator

bulkconfiguration_1_35.setCalculator(calculator)

bulkconfiguration_1_35.update()

nlsave('VSWGT.hdf5', bulkconfiguration_1_35)


# %% OptimizeGeometry

optimized_configuration = OptimizeGeometry(
    configuration=bulkconfiguration_1_35,
    max_steps=1000,
    constraints=[
        BravaisLatticeConstraint()
    ]
)

nlsave('VSWGT.hdf5', optimized_configuration)


# %% Bandstructure

bandstructure = Bandstructure(
    configuration=bulkconfiguration_1_35,
    route=['M', 'G', 'K', 'M']
)
nlsave('VSWGT.hdf5', bandstructure)


# %% ChemicalPotential

chemical_potential = ChemicalPotential(
    configuration=bulkconfiguration_1_35
)
nlsave('VSWGT.hdf5', chemical_potential)


# %% DensityOfStates

kpoints = MonkhorstPackGrid(
    na=12,
    nb=12,
    nc=1
)

density_of_states = DensityOfStates(
    configuration=bulkconfiguration_1_35,
    kpoints=kpoints
)
nlsave('VSWGT.hdf5', density_of_states)


# %% EffectivePotential

effective_potential = EffectivePotential(
    configuration=bulkconfiguration_1_35
)
nlsave('VSWGT.hdf5', effective_potential)


# %% ElectronDifferenceDensity

electron_difference_density = ElectronDifferenceDensity(
    configuration=bulkconfiguration_1_35
)
nlsave('VSWGT.hdf5', electron_difference_density)


# %% ElectronLocalizationFunction

electron_localization_function = ElectronLocalizationFunction(
    configuration=bulkconfiguration_1_35
)
nlsave('VSWGT.hdf5', electron_localization_function)


# %% MullikenPopulation

mulliken_population = MullikenPopulation(
    configuration=bulkconfiguration_1_35
)
nlsave('VSWGT.hdf5', mulliken_population)


# %% TotalEnergy

total_energy = TotalEnergy(
    configuration=bulkconfiguration_1_35
)
nlsave('VSWGT.hdf5', total_energy)
