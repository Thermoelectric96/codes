# %% DeviceConfiguration_0 (3)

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
                              [  2.963527034724,  10.803369153451,   7.411536392419],
                              [  6.913527034724,  10.803369153451,   7.411536392419],
                              [ 10.863527034724,  10.803369153451,   7.411536392419],
                              [  2.963473254649,   9.196630846549,   9.692465332323],
                              [  6.913473254649,   9.196630846549,   9.692465332323],
                              [ 10.863473254649,   9.196630846549,   9.692465332323],
                              [  0.988527034724,  10.803369153451,  10.832336737368],
                              [  4.938527034724,  10.803369153451,  10.832336737368],
                              [  8.888527034724,  10.803369153451,  10.832336737368],
                              [  0.988473254649,   9.196630846549,  13.113265677272],
                              [  8.888473254649,   9.196630846549,  13.113265677272],
                              [  2.963527034724,  10.803369153451,  14.253137082316],
                              [  6.913527034724,  10.803369153451,  14.253137082316],
                              [ 10.863527034724,  10.803369153451,  14.253137082316],
                              [  2.963473254649,   9.196630846549,  16.53406602222 ],
                              [  6.913473254649,   9.196630846549,  16.53406602222 ],
                              [ 10.863473254649,   9.196630846549,  16.53406602222 ],
                              [  0.988527034724,  10.803369153451,  17.673937427265],
                              [  4.938527034724,  10.803369153451,  17.673937427265],
                              [  8.888527034724,  10.803369153451,  17.673937427265],
                              [  0.988473254649,   9.196630846549,  19.954866367169],
                              [  4.938473254649,   9.196630846549,  19.954866367169],
                              [  8.888473254649,   9.196630846549,  19.954866367169],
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

deviceconfiguration_0_3 = DeviceConfiguration(
    central_region,
    [left_electrode, right_electrode],
    equivalent_electrode_lengths=[6.841600689897, 6.841600689897]*Angstrom,
    transverse_electrode_repetitions=[[3, 1], [3, 1]],
    )
deviceconfiguration_0_3_name = "deviceconfiguration_0_3"

nlsave('VFFGeVPn.hdf5', deviceconfiguration_0_3)


# %% Set ForceFieldCalculator

# %% ForceFieldCalculator

potentialSet = QuantumATK_MTP_GST_2022_12()
calculator = TremoloXCalculator(parameters=potentialSet)


nlsave('VFFGeVPn.hdf5', calculator)


# %% Set Calculator

deviceconfiguration_0_3.setCalculator(calculator)

deviceconfiguration_0_3.update()

nlsave('VFFGeVPn.hdf5', deviceconfiguration_0_3)


# %% OptimizeGeometry

optimized_configuration = OptimizeGeometry(
    configuration=deviceconfiguration_0_3,
    max_steps=1000
)

nlsave('VFFGeVPn.hdf5', optimized_configuration)


# %% DynamicalMatrix

dynamical_matrix = DynamicalMatrix(
    configuration=optimized_configuration,
    filename='VFFGeVPn.hdf5',
    object_id='dm',
    calculator=calculator
)
dynamical_matrix.update()


# %% Forces

forces = Forces(
    configuration=optimized_configuration
)
nlsave('VFFGeVPn.hdf5', forces)


# %% PhononTransmissionSpectrum

phonon_transmission_spectrum = PhononTransmissionSpectrum(
    dynamical_matrix=dynamical_matrix,
    configuration=optimized_configuration
)
nlsave('VFFGeVPn.hdf5', phonon_transmission_spectrum)


# %% TotalEnergy

total_energy = TotalEnergy(
    configuration=optimized_configuration
)
nlsave('VFFGeVPn.hdf5', total_energy)


# %% VibrationalMode

vibrational_mode = VibrationalMode(
    dynamical_matrix=dynamical_matrix,
    configuration=optimized_configuration
)
nlsave('VFFGeVPn.hdf5', vibrational_mode)
