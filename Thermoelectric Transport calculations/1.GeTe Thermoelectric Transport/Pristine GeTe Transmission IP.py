# %% DeviceConfiguration_2 (22)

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
                           Tellurium, Tellurium, Tellurium, Germanium, Germanium, Germanium,
                           Tellurium, Tellurium, Tellurium, Germanium, Germanium, Germanium,
                           Tellurium, Germanium, Tellurium, Germanium, Tellurium, Germanium,
                           Tellurium, Germanium, Tellurium, Germanium, Tellurium, Germanium]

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
                              [  2.96348148431 ,  10.76202390554 ,   7.405316888416],
                              [  6.91348148431 ,  10.76202390554 ,   7.405316888416],
                              [ 10.86348148431 ,  10.76202390554 ,   7.405316888416],
                              [  2.96350069199 ,   9.219124338567,   9.693214889649],
                              [  6.91350069199 ,   9.219124338567,   9.693214889649],
                              [ 10.86350069199 ,   9.219124338567,   9.693214889649],
                              [  0.988499467596,  10.779099144766,  10.83161687952 ],
                              [  4.938499467596,  10.779099144766,  10.83161687952 ],
                              [  8.888499467596,  10.779099144766,  10.83161687952 ],
                              [  0.988500533725,   9.220991269928,  13.113055699329],
                              [  4.938500533725,   9.220991269928,  13.113055699329],
                              [  8.888500533725,   9.220991269928,  13.113055699329],
                              [  2.96349940668 ,  10.778401473164,  14.253328495652],
                              [  6.91349940668 ,  10.778401473164,  14.253328495652],
                              [ 10.86349940668 ,  10.778401473164,  14.253328495652],
                              [  2.96350053039 ,   9.220479680721,  16.533465578807],
                              [  6.91350053039 ,   9.220479680721,  16.533465578807],
                              [ 10.86350053039 ,   9.220479680721,  16.533465578807],
                              [  0.988500443852,  10.780169161484,  17.671657132244],
                              [  4.938500443852,  10.780169161484,  17.671657132244],
                              [  8.888500443852,  10.780169161484,  17.671657132244],
                              [  0.988520190074,   9.240567343716,  19.966234091632],
                              [  4.938520190074,   9.240567343716,  19.966234091632],
                              [  8.888520190074,   9.240567343716,  19.966234091632],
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

deviceconfiguration_2_22 = DeviceConfiguration(
    central_region,
    [left_electrode, right_electrode],
    equivalent_electrode_lengths=[6.841600689897, 6.841600689897]*Angstrom,
    transverse_electrode_repetitions=[[3, 1], [3, 1]],
    )
deviceconfiguration_2_22_name = "deviceconfiguration_2_22"

nlsave('DFFAmGeTe48Trans.hdf5', deviceconfiguration_2_22)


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

nlsave('DFFAmGeTe48Trans.hdf5', calculator)


# %% Set Calculator

deviceconfiguration_2_22.setCalculator(calculator)

deviceconfiguration_2_22.update()

nlsave('DFFAmGeTe48Trans.hdf5', deviceconfiguration_2_22)


# %% ChemicalPotential

chemical_potential = ChemicalPotential(
    configuration=deviceconfiguration_2_22
)
nlsave('DFFAmGeTe48Trans.hdf5', chemical_potential)


# %% DeviceDensityOfStates

device_density_of_states = DeviceDensityOfStates(
    configuration=deviceconfiguration_2_22
)
nlsave('DFFAmGeTe48Trans.hdf5', device_density_of_states)


# %% ElectronDifferenceDensity

electron_difference_density = ElectronDifferenceDensity(
    configuration=deviceconfiguration_2_22
)
nlsave('DFFAmGeTe48Trans.hdf5', electron_difference_density)


# %% ElectronLocalizationFunction

electron_localization_function = ElectronLocalizationFunction(
    configuration=deviceconfiguration_2_22
)
nlsave('DFFAmGeTe48Trans.hdf5', electron_localization_function)


# %% ElectrostaticDifferencePotential

electrostatic_difference_potential = ElectrostaticDifferencePotential(
    configuration=deviceconfiguration_2_22
)
nlsave('DFFAmGeTe48Trans.hdf5', electrostatic_difference_potential)


# %% MolecularEnergySpectrum

molecular_energy_spectrum = MolecularEnergySpectrum(
    configuration=deviceconfiguration_2_22
)
nlsave('DFFAmGeTe48Trans.hdf5', molecular_energy_spectrum)


# %% ProjectedLocalDensityOfStates

projected_local_density_of_states = ProjectedLocalDensityOfStates(
    configuration=deviceconfiguration_2_22
)
nlsave('DFFAmGeTe48Trans.hdf5', projected_local_density_of_states)


# %% TotalEnergy

total_energy = TotalEnergy(
    configuration=deviceconfiguration_2_22
)
nlsave('DFFAmGeTe48Trans.hdf5', total_energy)


# %% TransmissionSpectrum

transmission_spectrum = TransmissionSpectrum(
    configuration=deviceconfiguration_2_22,
    energies=numpy.linspace(-4.0, 4.0, 101)*eV
)
nlsave('DFFAmGeTe48Trans.hdf5', transmission_spectrum)
