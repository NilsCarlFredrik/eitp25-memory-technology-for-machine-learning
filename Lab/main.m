%% skit
% % [test] = xlsread(['Compliance_Data_1','\','RESET_01.csv'],['B259:C2500']);
% % [data] = xlsread([folder,'\',baseFileName],['B259:C2500']);
% % test = xlsread('Compliance_Data_1\RESET_01.csv', 'B259:C2500');
% % [data] = csvread(['Voltage_Range_Data_1\RESET_01.csv'],'B259..C2500');
% %  xlsread("Compliance_Data_1\RESET_01.csv
% 
% % Load first cycle of set and reset data
% 
% set_file = 'Compliance_Data_1\SET_01.csv';
% reset_file = 'Compliance_Data_1\RESET_01.csv';
% 
% range_set = [259 1 959 2];
% range_reset = [259 1 659 2];
% 
% set_data = dlmread(set_file, ',' , range_set);
% reset_data = dlmread(reset_file, ',' , range_reset);
% %% 
% reset_data = [];
% set_data = [];
% data = [];
% for i = 1:10
%     if i < 10
%         indx = "0" + string(i);
%     else
%         indx = string(i);
%     end
%     
%     set_file = 'Compliance_Data_1\SET_' + indx + '.csv';
%     reset_file = 'Compliance_Data_1\RESET_' + indx + '.csv';
%     
%     data = [data ;  dlmread(set_file, ',' , range); dlmread(reset_file, ',' , range);];
% 
% %     reset_data = [reset_data ; dlmread(reset_file, ',' , range)];
% %     set_data = [reset_data ; dlmread(set_file, ',' , range)];
% end
% 
% V_TE = data(:,1);
% I_TE = abs(data(:,2));
% 
% 
% % V_TE = [reset_data(:,1); set_data(:,1)];
% % I_TE = abs([reset_data(:,2); set_data(:,2)]);
%
%
% figure(1)
% semilogy(V_TE,I_TE)
% grid on
%% Part 1: Complience and voltage range

% Fult, men palla fixa
type = 2;                % 1 = complience , 2 = voltage range
measurement_nr = 2;      % Choose which measurement number
nr_of_cycles = 10;       % Choose nr of cycles

% Fult men palla fixa
range_nr = measurement_nr;
if type == 1 
    type_name = 'Compliance_Data_';
elseif type == 2
    type_name = 'Voltage_Range_Data_';
    range_nr = range_nr + 2;
end

% Set ranges 
range_set = [259 1 959 2    % Complience 1
             256 1 496 2;   % Complience 2
             259 1 559 2;   % Voltage range 1
             259 1 559 2];  % Voltage range 2

% Reset ranges
range_reset = [259 1 659 2; % Complience 1
               256 1 596 2; % Complience 2
               259 1 559 2; % Voltage range 1
               259 1 659 2];% Voltage range 2
           
V_table = [];
R_table = [];

V_TE_tot = [];
I_TE_tot = [];

hold off
for i = 1:10
    if i < 10
        indx = "0" + string(i);
    else
        indx = string(i);
    end
    
    % Get files
    set_file = type_name + string(measurement_nr) + '\SET_' + indx + '.csv';
    reset_file = type_name + string(measurement_nr) + '\RESET_' + indx + '.csv';
    % Get data
    set_data = dlmread(set_file, ',' , range_set(range_nr,:));
    reset_data = dlmread(reset_file, ',' , range_reset(range_nr,:));
    
    % save voltage, current and resistance for set
    V_TE_set = set_data(:,1);
    I_TE_set = abs(set_data(:,2));
    R_TE_set = V_TE_set./I_TE_set;
    
    % Find set switch index and values for V and R
    Vmax_set_indx = find(V_TE_set == max(V_TE_set), 1, 'first');
    switch_set_indx = find(R_TE_set < R_TE_set(Vmax_set_indx)*1.3, 1, 'first');
    R_set_switch = R_TE_set(switch_set_indx);
    V_set_switch = V_TE_set(switch_set_indx);
      
    % save voltage, current and resistance for reset
    V_TE_reset = reset_data(:,1);
    I_TE_reset = abs(reset_data(:,2));
    R_TE_reset = abs(V_TE_reset./I_TE_reset);

    % Find reset switch index and values for V and R
    Vmax_reset_indx = find(abs(V_TE_reset) == max(abs(V_TE_reset)), 1, 'first'); % Find Vmax
    switch_reset_indx = find(R_TE_reset > R_TE_reset(Vmax_reset_indx)*0.7, 1, 'first'); % Find
    R_reset_switch = R_TE_reset(switch_reset_indx);
    V_reset_switch = V_TE_reset(switch_reset_indx);
    
    % Create tables for set/reset voltage and resistance
    V_table = [V_table; V_set_switch V_reset_switch];
    R_table = [R_table; R_set_switch R_reset_switch];
    
    % Combine for more easily read plots
    V_TE = [V_TE_set; V_TE_reset];
    I_TE = [I_TE_set; I_TE_reset];
    
    % Save all cycles for future stuffs
    V_TE_tot = [V_TE_tot; V_TE];
    I_TE_tot = [I_TE_tot; I_TE];

    % Plot cycle and hold figure for next cycle
    figure(1)
    semilogy(V_TE,I_TE, '-', "color", '#6495ED');
    title("Ten set-reset cycles for " + strrep(type_name, '_', ' ') + string(measurement_nr));
    xlabel("Voltage [V]");
    ylabel("Current [A]")
    grid on
    hold on
    plot(V_TE(switch_set_indx), I_TE(switch_set_indx), 'r*');
%     plot(V_TE(Vmax_set_indx), I_TE(Vmax_set_indx), 'r*');
    plot(V_TE_reset(switch_reset_indx), I_TE_reset(switch_reset_indx), 'r*');
%     plot(V_TE_reset(Vmax_reset_indx), I_TE_reset(Vmax_reset_indx), 'r*');
    %pause(.5)
end
hold off

% Print the tables for voltage and resistance at set/reset
V_table
R_table

%Plot cummulative distribution
hold off
figure(2)
% cdfplot(V_TE_set)
cdfplot(V_table(:,1));
hold on
cdfplot(abs(V_table(:,2)));

legend('set', 'reset', 'Location', 'southeast');
title("CD plot for " + strrep(type_name, '_', ' ') + string(measurement_nr));
xlabel("Voltage [V]")
ylabel("Cummulative distribution")
hold off

% Plot cummulative distribution Resistance
hold off
figure(3)
% cdfplot(V_TE_set)
cdfplot(R_table(:,1));
hold on
cdfplot(abs(R_table(:,2)));

% set(gca,'XScale','log')
legend('LRS', 'HRS', 'Location', 'southeast');
title("CD plot HRS, LRS for " + strrep(type_name, '_', ' ') + string(measurement_nr));
xlabel("Resistance [R]")
ylabel("Cummulative distribution")
hold off

% Plot cummulative distribution Resistance
hold off
figure(4)
% cdfplot(V_TE_set)
cdfplot(R_table(:,1));
hold on
cdfplot(abs(R_table(:,2)));

set(gca,'XScale','log')
legend('LRS', 'HRS', 'Location', 'southeast');
title("CD plot HRS, LRS for " + strrep(type_name, '_', ' ') + string(measurement_nr));
xlabel("Resistance [R]")
ylabel("Cummulative distribution")
hold off


%% Part 2: Pulsed data

% xlsread('Pulsed\Pulsed_Data.csv',1,'B150:D8549');

% pulsed_data = dlmread('Pulsed\Pulsed_Data.csv', ',' , [150 1 8549 3]);
pulsed_data = dlmread('Pulsed\Pulsed_Data.csv', ',' , [149 1 8548 3]);


% For the pulsed data, it contains 3 cycles of READ-SET-READ-RESET-READ with 
% a length of 28 ms such that the total length is 3x28ms. Using the READs, it
% is possible to determine the resistance after SET and RESET. To extract the
% data, the commands elow can be used:

t_cycle = 28e-3;

time = pulsed_data(:,1);
V_G = pulsed_data(:,2);
I_TE = pulsed_data(:,3);

V_read = 0.05;

hold off
figure(4)
plot(time, I_TE)
xlabel('time [s]')
ylabel('I [A]')
title('Pulsed data')
hold on
set_p = plot(time(set_max_indx(1)), I_TE(set_max_indx(1)), 'ro');
reset_p = plot(time(reset_max_indx(1)), I_TE(reset_max_indx(1)), 'mo');
read_p = plot(t_read, I_read, 'color', '#00DD00', 'LineWidth', 3);
legend([set_p reset_p read_p(1)], 'set', 'reset', 'read');
hold off





%% Find mean current, resistance and energy for read

read_indx = [find((0.0025 < time & time < 0.0035)), ... 
          find((0.0135 < time & time < 0.0145)), ...
          find((0.0235 < time & time < 0.0245))];

t_read = [time(read_indx)];
I_read = [I_TE(read_indx)];

I_read_mean = mean(I_read)
R_read_mean = I_read_mean/V_read
E_read = I_read_mean.*V_read.*(t_read(end,:) - t_read(1,:)) %[W]

%% 

set_max_indx = find(I_TE>5.19e-05)
reset_max_indx = find(I_TE<-2.46e-05);

set_indx = find(I_TE(1:(length(I_TE)/3))>(max(max(I_TE(read_indx)))));
reset_indx = find(I_TE(1:(length(I_TE)/3)) < -0.005e-5)

E_set = mean(V_table(:,1)) * mean(I_TE(set_indx)) * (time(set_indx(end)) - time(set_indx(1)))
E_reset = mean(V_table(:,2)) * mean(I_TE(reset_indx)) * (time(reset_indx(end)) - time(reset_indx(1)))

%% Plot

hold off
figure(4)
plot(time, I_TE)
xlabel('time [s]')
ylabel('I [A]')
title('Pulsed data')
hold on
set_p = plot(time(set_max_indx(1)), I_TE(set_max_indx(1)), 'ro');
reset_p = plot(time(reset_max_indx(1)), I_TE(reset_max_indx(1)), 'mo');
read_p = plot(t_read, I_read, 'color', '#00DD00', 'LineWidth', 3);
legend([set_p reset_p read_p(1)], 'set', 'reset', 'read');
plot(time(reset_indx),I_TE(reset_indx), '*')
plot(time(set_indx),I_TE(set_indx), '*')
hold off






%% "Animation" just for fun 

range_reset = [259 1 659 2];
range_set = [259 1 959 2];

hold off
for i = 1:10
    if i < 10
        indx = "0" + string(i);
    else
        indx = string(i);
    end
    
    set_file = 'Compliance_Data_1\SET_' + indx + '.csv';
    reset_file = 'Compliance_Data_1\RESET_' + indx + '.csv';
    
    set_data = dlmread(set_file, ',' , range_set);
    reset_data = dlmread(reset_file, ',' , range_reset);
    
    V_TE = [set_data(:,1); reset_data(:,1)];
    I_TE = abs([set_data(:,2); reset_data(:,2)]);
    
    for j = 1:5:length(V_TE)-2
        figure(10)
        semilogy(V_TE(j:j+5),I_TE(j:j+5), 'go-')
        grid on
        hold on
        pause(0.000000001)
    end
    
end

hold off

































