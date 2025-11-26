# %% DeviceConfiguration_2 (23)

# -------------------------------------------------------------
# Left Electrode
# -------------------------------------------------------------

# Set up lattice
vector_a = [3.9500000000000006, 0.0, 0.0]*Angstrom
vector_b = [0.0, 20.0, 0.0]*Angstrom
vector_c = [0.0, 0.0, 6.841600689897]*Angstrom
left_electrode_lattice = UnitCell(vector_a, vector_b, vector_c)

# Define elements
left_electrode_elements = [Tellurium, Germanium, Tellurium, Germanium]

# Define coordinates
left_electrode_coordinates = [[  2.963527034724,  10.803369153451,   0.569935702522],
                              [  2.963473254649,   9.196630846549,   2.850864642426],
                              [  0.988527034724,  10.803369153451,   3.990736047471],
                              [  0.988473254649,   9.196630846549,   6.271664987375]]*Angstrom

# Set up configuration
left_electrode = BulkConfiguration(
    bravais_lattice=left_electrode_lattice,
    elements=left_electrode_elements,
    cartesian_coordinates=left_electrode_coordinates
    )

# -------------------------------------------------------------
# Right Electrode
# -------------------------------------------------------------

# Set up lattice
vector_a = [3.9500000000000006, 0.0, 0.0]*Angstrom
vector_b = [0.0, 20.0, 0.0]*Angstrom
vector_c = [0.0, 0.0, 6.841600689897]*Angstrom
right_electrode_lattice = UnitCell(vector_a, vector_b, vector_c)

# Define elements
right_electrode_elements = [Tellurium, Germanium, Tellurium, Germanium]

# Define coordinates
right_electrode_coordinates = [[  2.963527034724,  10.803369153451,   0.569935702522],
                               [  2.963473254649,   9.196630846549,   2.850864642426],
                               [  0.988527034724,  10.803369153451,   3.990736047471],
                               [  0.988473254649,   9.196630846549,   6.271664987375]]*Angstrom

# Set up configuration
right_electrode = BulkConfiguration(
    bravais_lattice=right_electrode_lattice,
    elements=right_electrode_elements,
    cartesian_coordinates=right_electrode_coordinates
    )

# -------------------------------------------------------------
# Central Region
# -------------------------------------------------------------

# Set up lattice
vector_a = [11.850000000000001, 0.0, 0.0]*Angstrom
vector_b = [0.0, 20.0, 0.0]*Angstrom
vector_c = [0.0, 0.0, 27.366402759588198]*Angstrom
central_region_lattice = UnitCell(vector_a, vector_b, vector_c)

# Define elements
central_region_elements = [Tellurium, Germanium, Tellurium, Germanium, Tellurium, Germanium,
                           Tellurium, Germanium, Tellurium, Germanium, Tellurium, Germanium,
                           Tellurium, Tellurium, Tellurium, Germanium, Germanium, Germanium,
                           Tellurium, Tellurium, Tellurium, Germanium, Germanium, Germanium,
                           Tellurium, Tellurium, Germanium, Germanium, Germanium, Tellurium,
                           Tellurium, Tellurium, Germanium, Germanium, Germanium, Tellurium,
                           Germanium, Tellurium, Germanium, Tellurium, Germanium, Tellurium,
                           Germanium, Tellurium, Germanium, Tellurium, Germanium]

# Define coordinates
central_region_coordinates = [[  2.963527034724,  10.803369153451,   0.569935702522],
                              [  2.963473254649,   9.196630846549,   2.850864642426],
                              [  0.988527034724,  10.803369153451,   3.990736047471],
                              [  0.988473254649,   9.196630846549,   6.271664987375],
                              [  6.913527034724,  10.803369153451,   0.569935702522],
                              [  6.913473254649,   9.196630846549,   2.850864642426],
                              [  4.938527034724,  10.803369153451,   3.990736047471],
                              [  4.938473254649,   9.196630846549,   6.271664987375],
                              [ 10.863527034724,  10.803369153451,   0.569935702522],
                              [ 10.863473254649,   9.196630846549,   2.850864642426],
                              [  8.888527034724,  10.803369153451,   3.990736047471],
                              [  8.888473254649,   9.196630846549,   6.271664987375],
                              [  2.971437526853,  10.741509339139,   7.44217748874 ],
                              [  6.913477367901,  10.721664236265,   7.459574646778],
                              [ 10.85551725061 ,  10.741508612064,   7.442178594487],
                              [  2.969308114373,   9.205731614252,   9.73843962299 ],
                              [  6.91349332751 ,   9.183327660911,   9.774813008115],
                              [ 10.857675882393,   9.205731671874,   9.738441053682],
                              [  0.988493458433,  10.773083211726,  10.845287370349],
                              [  4.975559033934,  10.742384920504,  10.938355443659],
                              [  8.851427663551,  10.742386693258,  10.938355774256],
                              [  0.988498704126,   9.212125970272,  13.107805053782],
                              [  5.358625801982,   9.358203926838,  13.369348843115],
                              [  8.468374055951,   9.358202858141,  13.369349887717],
                              [  3.041951113892,  10.73956770756 ,  14.233460949941],
                              [ 10.785049818771,  10.739568638992,  14.233461324373],
                              [  3.009467195896,   9.192319469292,  16.497252235493],
                              [  6.913505588605,   9.367699828516,  16.023692323332],
                              [ 10.817549470921,   9.192318007976,  16.497250691435],
                              [  0.988509250619,  10.729041624349,  17.627194155128],
                              [  4.99424120018 ,  10.755297294604,  17.579225245858],
                              [  8.832777044049,  10.75529031629 ,  17.579228875828],
                              [  0.988526964642,   9.241755529377,  19.956994785565],
                              [  4.940299069087,   9.258162439438,  19.945302855906],
                              [  8.886755128899,   9.258159150007,  19.945307559703],
                              [  2.963527034724,  10.803369153451,  21.094737772213],
                              [  2.963473254649,   9.196630846549,  23.375666712117],
                              [  0.988527034724,  10.803369153451,  24.515538117162],
                              [  0.988473254649,   9.196630846549,  26.796467057066],
                              [  6.913527034724,  10.803369153451,  21.094737772213],
                              [  6.913473254649,   9.196630846549,  23.375666712117],
                              [  4.938527034724,  10.803369153451,  24.515538117162],
                              [  4.938473254649,   9.196630846549,  26.796467057066],
                              [ 10.863527034724,  10.803369153451,  21.094737772213],
                              [ 10.863473254649,   9.196630846549,  23.375666712117],
                              [  8.888527034724,  10.803369153451,  24.515538117162],
                              [  8.888473254649,   9.196630846549,  26.796467057066]]*Angstrom

# Set up configuration
central_region = BulkConfiguration(
    bravais_lattice=central_region_lattice,
    elements=central_region_elements,
    cartesian_coordinates=central_region_coordinates
    )

deviceconfiguration_2_23 = DeviceConfiguration(
    central_region,
    [left_electrode, right_electrode],
    equivalent_electrode_lengths=[6.841600689897, 6.841600689897]*Angstrom,
    transverse_electrode_repetitions=[[3, 1], [3, 1]],
    )
deviceconfiguration_2_23_name = "deviceconfiguration_2_23"

nlsave('VTeAmGTransFF.hdf5', deviceconfiguration_2_23)


# %% Set DeviceLCAOCalculator

# %% DeviceLCAOCalculator

#----------------------------------------
# Exchange-Correlation
#----------------------------------------
exchange_correlation = GGA.PBE

correction_extension = GrimmeDFTD2(
    element_parameters={
        Germanium: [1.727*Angstrom, 17.1*J*nm**6/mol],
        Tellurium: [1.892*Angstrom, 31.74*J*nm**6/mol],
    }
)

k_point_sampling = MonkhorstPackGrid(
    na=3,
    nb=2,
    nc=138
)

numerical_accuracy_parameters = NumericalAccuracyParameters(
    k_point_sampling=k_point_sampling
)

iteration_control_parameters = IterationControlParameters(
    tolerance=1e-05,
    max_steps=1000
)

calculator = DeviceLCAOCalculator(
    exchange_correlation=exchange_correlation,
    numerical_accuracy_parameters=numerical_accuracy_parameters,
    iteration_control_parameters=iteration_control_parameters,
    checkpoint_handler=NoCheckpointHandler,
    correction_extension=correction_extension
)

nlsave('VTeAmGTransFF.hdf5', calculator)


# %% Set Calculator

deviceconfiguration_2_23.setCalculator(calculator)

deviceconfiguration_2_23.update()

nlsave('VTeAmGTransFF.hdf5', deviceconfiguration_2_23)


# %% ChemicalPotential

chemical_potential = ChemicalPotential(
    configuration=deviceconfiguration_2_23
)
nlsave('VTeAmGTransFF.hdf5', chemical_potential)


# %% DeviceDensityOfStates

device_density_of_states = DeviceDensityOfStates(
    configuration=deviceconfiguration_2_23
)
nlsave('VTeAmGTransFF.hdf5', device_density_of_states)


# %% EffectivePotential

effective_potential = EffectivePotential(
    configuration=deviceconfiguration_2_23
)
nlsave('VTeAmGTransFF.hdf5', effective_potential)


# %% ElectronLocalizationFunction

electron_localization_function = ElectronLocalizationFunction(
    configuration=deviceconfiguration_2_23
)
nlsave('VTeAmGTransFF.hdf5', electron_localization_function)


# %% ElectronDifferenceDensity

electron_difference_density = ElectronDifferenceDensity(
    configuration=deviceconfiguration_2_23
)
nlsave('VTeAmGTransFF.hdf5', electron_difference_density)


# %% ElectrostaticDifferencePotential

electrostatic_difference_potential = ElectrostaticDifferencePotential(
    configuration=deviceconfiguration_2_23
)
nlsave('VTeAmGTransFF.hdf5', electrostatic_difference_potential)


# %% MolecularEnergySpectrum

molecular_energy_spectrum = MolecularEnergySpectrum(
    configuration=deviceconfiguration_2_23
)
nlsave('VTeAmGTransFF.hdf5', molecular_energy_spectrum)


# %% TransmissionSpectrum

transmission_spectrum = TransmissionSpectrum(
    configuration=deviceconfiguration_2_23,
    energies=numpy.linspace(-4.0, 4.0, 101)*eV
)
nlsave('VTeAmGTransFF.hdf5', transmission_spectrum)


# %% TotalEnergy

total_energy = TotalEnergy(
    configuration=deviceconfiguration_2_23
)
nlsave('VTeAmGTransFF.hdf5', total_energy)
