# %% DeviceConfiguration_2 (13)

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
                              [  2.969111316427,  10.770086757059,   7.409423146187],
                              [  6.90783804122 ,  10.770086844445,   7.409425083103],
                              [ 10.863475029591,  10.754514126716,   7.428678216559],
                              [  2.90361146242 ,   9.158741971638,   9.645209610787],
                              [  6.973357062599,   9.158745681896,   9.645214397443],
                              [ 10.863484951308,   9.254343792971,   9.755963156228],
                              [  1.029779260708,  10.787195964318,  10.870317354138],
                              [  4.938491291085,  10.403822682637,  10.982715821847],
                              [  8.847202844826,  10.787197226192,  10.870318219984],
                              [  0.869897304109,   9.246478855248,  13.163952584845],
                              [  9.007100360839,   9.246480168562,  13.16395257501 ],
                              [  3.122095578805,  10.421181217832,  14.164507588413],
                              [  6.754905892639,  10.42118150149 ,  14.164503132897],
                              [ 10.863505546026,  10.973009105456,  14.282644559905],
                              [  2.91098899898 ,   9.212156501385,  16.604087392351],
                              [  6.966045186855,   9.212154060326,  16.604089231036],
                              [ 10.863517103978,   9.367336765898,  16.52848739214 ],
                              [  1.004707795123,  10.912715786084,  17.660080111642],
                              [  4.938521227299,  10.800052136037,  17.608494395471],
                              [  8.872336527628,  10.912717493487,  17.66008085747 ],
                              [  0.987861552458,   9.29018471414 ,  19.900637725864],
                              [  4.938530589353,   9.274691698511,  19.91766678991 ],
                              [  8.889199470077,   9.290185833567,  19.900636346451],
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

deviceconfiguration_2_13 = DeviceConfiguration(
    central_region,
    [left_electrode, right_electrode],
    equivalent_electrode_lengths=[6.841600689897, 6.841600689897]*Angstrom,
    transverse_electrode_repetitions=[[3, 1], [3, 1]],
    )
deviceconfiguration_2_13_name = "deviceconfiguration_2_13"

nlsave('VAmGeVTrans.hdf5', deviceconfiguration_2_13)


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

nlsave('VAmGeVTrans.hdf5', calculator)


# %% Set Calculator

deviceconfiguration_2_13.setCalculator(calculator)

deviceconfiguration_2_13.update()

nlsave('VAmGeVTrans.hdf5', deviceconfiguration_2_13)


# %% ChemicalPotential

chemical_potential = ChemicalPotential(
    configuration=deviceconfiguration_2_13
)
nlsave('VAmGeVTrans.hdf5', chemical_potential)


# %% DeviceDensityOfStates

device_density_of_states = DeviceDensityOfStates(
    configuration=deviceconfiguration_2_13
)
nlsave('VAmGeVTrans.hdf5', device_density_of_states)


# %% ElectronDifferenceDensity

electron_difference_density = ElectronDifferenceDensity(
    configuration=deviceconfiguration_2_13
)
nlsave('VAmGeVTrans.hdf5', electron_difference_density)


# %% ElectronLocalizationFunction

electron_localization_function = ElectronLocalizationFunction(
    configuration=deviceconfiguration_2_13
)
nlsave('VAmGeVTrans.hdf5', electron_localization_function)


# %% ElectrostaticDifferencePotential

electrostatic_difference_potential = ElectrostaticDifferencePotential(
    configuration=deviceconfiguration_2_13
)
nlsave('VAmGeVTrans.hdf5', electrostatic_difference_potential)


# %% MolecularEnergySpectrum

molecular_energy_spectrum = MolecularEnergySpectrum(
    configuration=deviceconfiguration_2_13
)
nlsave('VAmGeVTrans.hdf5', molecular_energy_spectrum)


# %% TransmissionSpectrum

transmission_spectrum = TransmissionSpectrum(
    configuration=deviceconfiguration_2_13,
    energies=numpy.linspace(-4.0, 4.0, 101)*eV
)
nlsave('VAmGeVTrans.hdf5', transmission_spectrum)


# %% TotalEnergy

total_energy = TotalEnergy(
    configuration=deviceconfiguration_2_13
)
nlsave('VAmGeVTrans.hdf5', total_energy)
