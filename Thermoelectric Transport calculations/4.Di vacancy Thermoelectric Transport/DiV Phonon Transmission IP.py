# %% DeviceConfiguration_2 (12)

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
                           Tellurium, Tellurium, Tellurium, Germanium, Germanium, Tellurium,
                           Tellurium, Germanium, Germanium, Germanium, Tellurium, Tellurium,
                           Tellurium, Germanium, Germanium, Germanium, Tellurium, Germanium,
                           Tellurium, Germanium, Tellurium, Germanium, Tellurium, Germanium,
                           Tellurium, Germanium, Tellurium, Germanium]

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
                              [  2.966518865599,  10.761424235516,   7.418125415429],
                              [  6.900170679511,  10.769716083642,   7.410909149796],
                              [ 10.862295305968,  10.760380268711,   7.411851026415],
                              [  2.93090859723 ,   9.129474577643,   9.638107247714],
                              [  6.941722871155,   9.202279129809,   9.682097963225],
                              [ 10.779960536371,   9.262809443926,   9.782653386496],
                              [  1.019339937698,  10.708183277852,  10.880128549571],
                              [  4.88737280382 ,  10.467034202524,  10.960987371165],
                              [  8.801008686379,  10.888737208812,  10.866182654569],
                              [  0.84830268521 ,   9.196745121347,  13.18697328911 ],
                              [  9.532368139123,   9.051641443541,  12.771954063137],
                              [  3.079533587749,  10.460772771236,  14.167538221161],
                              [ 10.831048147866,  10.974913628578,  14.241007783067],
                              [  2.933282354565,   9.235059150412,  16.598021851801],
                              [  6.900335558292,   9.036466324748,  17.322701275399],
                              [ 10.757983532711,   9.363314396003,  16.486234602383],
                              [  0.944691878779,  10.849103846515,  17.645412912014],
                              [  4.90510605924 ,  10.910167056602,  17.584814628274],
                              [  8.825457099079,  10.965531945928,  17.653966184537],
                              [  0.983288096129,   9.274222708292,  19.924713383978],
                              [  4.967208339162,   9.290109075556,  19.848639483642],
                              [  8.859349049073,   9.28534546592 ,  19.867427895907],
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

deviceconfiguration_2_12 = DeviceConfiguration(
    central_region,
    [left_electrode, right_electrode],
    equivalent_electrode_lengths=[6.841600689897, 6.841600689897]*Angstrom,
    transverse_electrode_repetitions=[[3, 1], [3, 1]],
    )
deviceconfiguration_2_12_name = "deviceconfiguration_2_12"

nlsave('VAmDIVTrans.hdf5', deviceconfiguration_2_12)


# %% Set DeviceLCAOCalculator

# %% DeviceLCAOCalculator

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
    numerical_accuracy_parameters=numerical_accuracy_parameters,
    iteration_control_parameters=iteration_control_parameters,
    checkpoint_handler=NoCheckpointHandler
)

nlsave('VAmDIVTrans.hdf5', calculator)


# %% Set Calculator

deviceconfiguration_2_12.setCalculator(calculator)

deviceconfiguration_2_12.update()

nlsave('VAmDIVTrans.hdf5', deviceconfiguration_2_12)


# %% ChemicalPotential

chemical_potential = ChemicalPotential(
    configuration=deviceconfiguration_2_12
)
nlsave('VAmDIVTrans.hdf5', chemical_potential)


# %% DeviceDensityOfStates

device_density_of_states = DeviceDensityOfStates(
    configuration=deviceconfiguration_2_12
)
nlsave('VAmDIVTrans.hdf5', device_density_of_states)


# %% ElectronDifferenceDensity

electron_difference_density = ElectronDifferenceDensity(
    configuration=deviceconfiguration_2_12
)
nlsave('VAmDIVTrans.hdf5', electron_difference_density)


# %% ElectronLocalizationFunction

electron_localization_function = ElectronLocalizationFunction(
    configuration=deviceconfiguration_2_12
)
nlsave('VAmDIVTrans.hdf5', electron_localization_function)


# %% TransmissionSpectrum

transmission_spectrum = TransmissionSpectrum(
    configuration=deviceconfiguration_2_12,
    energies=numpy.linspace(-4.0, 4.0, 101)*eV
)
nlsave('VAmDIVTrans.hdf5', transmission_spectrum)


# %% TotalEnergy

total_energy = TotalEnergy(
    configuration=deviceconfiguration_2_12
)
nlsave('VAmDIVTrans.hdf5', total_energy)
