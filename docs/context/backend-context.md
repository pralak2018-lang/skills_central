# Backend Context - SKILLS_CENTRAL

**Purpose:** Reference this document ONLY when working on backend API, business logic, or service layer.  
**Last Updated:** February 11, 2026  
**DO NOT load this context for frontend-only or database schema work.**

---

## Backend Technology Stack

- **Framework:** ASP.NET Core 8.0 (C#)
- **API Style:** RESTful API
- **Architecture:** Clean Architecture (Onion/Hexagonal)
- **ORM:** Entity Framework Core 8.0
- **Validation:** FluentValidation
- **Mapping:** AutoMapper
- **Testing:** xUnit, Moq, FluentAssertions

---

## Project Structure (Clean Architecture)

```
SkillsCentral.API/                  # Web API layer
  ├── Controllers/                  # API endpoints
  │   ├── AdminController.cs
  │   ├── AssessmentController.cs
  │   └── ManagerController.cs
  ├── Middleware/                   # Cross-cutting concerns
  │   ├── ExceptionHandlingMiddleware.cs
  │   └── AuthenticationMiddleware.cs
  ├── DTOs/                         # Data Transfer Objects
  │   ├── Request/
  │   └── Response/
  └── Program.cs                    # Application entry point

SkillsCentral.Application/          # Business logic layer
  ├── Services/                     # Service implementations
  │   ├── Interfaces/
  │   │   ├── IAssessmentService.cs
  │   │   ├── IManagerReviewService.cs
  │   │   └── IRoleService.cs
  │   └── Implementations/
  │       ├── AssessmentService.cs
  │       ├── ManagerReviewService.cs
  │       └── RoleService.cs
  ├── Validators/                   # FluentValidation validators
  │   ├── CreateAssessmentValidator.cs
  │   └── UpdateSkillRatingValidator.cs
  └── Mappings/                     # AutoMapper profiles
      └── AssessmentProfile.cs

SkillsCentral.Domain/               # Core domain layer
  ├── Entities/                     # Domain entities (from DB context)
  │   ├── Assessment.cs
  │   ├── Skill.cs
  │   └── User.cs
  ├── Enums/                        # Domain enums
  │   ├── AssessmentStatus.cs
  │   └── ReviewStatus.cs
  └── Exceptions/                   # Domain exceptions
      ├── NotFoundException.cs
      └── UnauthorizedException.cs

SkillsCentral.Infrastructure/       # Data access layer
  ├── Persistence/
  │   ├── SkillsCentralDbContext.cs
  │   ├── Repositories/
  │   │   ├── IRepository.cs        # Generic repository interface
  │   │   └── Repository.cs         # Generic repository implementation
  │   └── Migrations/               # EF Core migrations
  └── Services/                     # External service integrations
      └── EmailService.cs           # (future: notifications)
```

---

## Clean Architecture Principles

### Dependency Flow
```
API → Application → Domain
  ↓
Infrastructure → Application
```

**Rules:**
1. **Domain layer:** No dependencies (pure C# entities, enums)
2. **Application layer:** Depends only on Domain
3. **Infrastructure layer:** Depends on Domain and Application (data access)
4. **API layer:** Depends on all layers (composition root)

### Example: Assessment Creation Flow
```
1. Controller (API) receives HTTP POST
2. Validates DTO (FluentValidation)
3. Calls AssessmentService.CreateAssessment (Application)
4. Service validates business rules (employee has role assigned)
5. Service calls Repository.Add (Infrastructure)
6. Repository saves to database via EF Core
7. AutoMapper maps entity → DTO
8. Controller returns HTTP 201 Created with DTO
```

---

## RESTful API Design

### Base URL
```
Development: https://localhost:5001/api
Production: https://skills-central.company.com/api
```

### API Versioning
Header-based versioning:
```http
X-API-Version: 1.0
```

### Standard Response Format

**Success Response:**
```json
{
  "success": true,
  "data": { /* entity or list */ },
  "meta": {
    "timestamp": "2026-02-11T10:30:00Z",
    "requestId": "abc-123-def"
  }
}
```

**Error Response:**
```json
{
  "success": false,
  "error": {
    "code": "RESOURCE_NOT_FOUND",
    "message": "Assessment with ID 123 not found",
    "details": [
      { "field": "assessmentId", "issue": "Invalid ID" }
    ]
  },
  "meta": {
    "timestamp": "2026-02-11T10:30:00Z",
    "requestId": "abc-123-def"
  }
}
```

**Pagination Response:**
```json
{
  "success": true,
  "data": [ /* items */ ],
  "pagination": {
    "page": 1,
    "pageSize": 20,
    "totalCount": 156,
    "totalPages": 8,
    "hasNext": true,
    "hasPrevious": false
  }
}
```

---

## API Endpoints Specification

### Admin Endpoints

#### Products
```http
GET    /api/admin/products                    # List all products
POST   /api/admin/products                    # Create product
GET    /api/admin/products/{id}               # Get product by ID
PUT    /api/admin/products/{id}               # Update product
DELETE /api/admin/products/{id}               # Soft delete product
```

#### Skills
```http
GET    /api/admin/skills?productId={id}       # List skills by product
POST   /api/admin/skills                      # Create skill
GET    /api/admin/skills/{id}                 # Get skill by ID
PUT    /api/admin/skills/{id}                 # Update skill (including RatingScaleMax)
DELETE /api/admin/skills/{id}                 # Soft delete skill
```

#### Roles
```http
GET    /api/admin/roles?productId={id}        # List roles by product
POST   /api/admin/roles                       # Create role
GET    /api/admin/roles/{id}                  # Get role by ID
PUT    /api/admin/roles/{id}                  # Update role
DELETE /api/admin/roles/{id}                  # Soft delete role
```

#### Role-Skills Assignment
```http
GET    /api/admin/roles/{roleId}/skills       # Get skills for role
POST   /api/admin/roles/{roleId}/skills       # Assign skills to role
DELETE /api/admin/roles/{roleId}/skills/{skillId}  # Remove skill from role
PUT    /api/admin/roles/{roleId}/skills/{skillId}  # Update skill properties (IsMandatory)
```

#### Users
```http
GET    /api/admin/users                       # List all users
POST   /api/admin/users                       # Create user
GET    /api/admin/users/{id}                  # Get user by ID
PUT    /api/admin/users/{id}                  # Update user (including ManagerId, CoManagerId)
DELETE /api/admin/users/{id}                  # Soft delete user
```

#### User-Roles Assignment
```http
GET    /api/admin/users/{userId}/roles        # Get roles assigned to user
POST   /api/admin/users/{userId}/roles        # Assign role to user
DELETE /api/admin/users/{userId}/roles/{roleId}  # Remove role from user
```

---

### Employee Endpoints

#### Assessments
```http
GET    /api/assessments                       # Get current user's assessments
POST   /api/assessments                       # Create new assessment
GET    /api/assessments/{id}                  # Get assessment by ID (own only)
PUT    /api/assessments/{id}                  # Update assessment (draft only)
POST   /api/assessments/{id}/submit           # Submit assessment for review
DELETE /api/assessments/{id}                  # Delete assessment (draft only)
```

**Access Control:**
- User can only access own assessments
- Cannot update/delete after submission

#### Assessment Skills
```http
GET    /api/assessments/{assessmentId}/skills              # Get all skills in assessment
PUT    /api/assessments/{assessmentId}/skills/{skillId}   # Update skill rating and comments
```

**Request Body (Update Skill Rating):**
```json
{
  "selfRating": 4,
  "employeeComments": "Comfortable with React Hooks and Context API"
}
```

---

### Manager Endpoints

#### Reviews Dashboard
```http
GET    /api/manager/direct-reports            # Get manager's direct reports (ManagerId + CoManagerId)
GET    /api/manager/pending-reviews           # Get pending assessments from direct reports
GET    /api/manager/reviews/{reviewId}        # Get specific review
```

**Access Control:**
- Manager can only see employees where (employee.ManagerId = currentUserId OR employee.CoManagerId = currentUserId)

#### Manager Reviews
```http
POST   /api/manager/assessments/{assessmentId}/reviews    # Create manager review
PUT    /api/manager/reviews/{reviewId}                    # Update review (in-progress only)
POST   /api/manager/reviews/{reviewId}/submit             # Submit review (mark complete)
```

**Request Body (Create Review):**
```json
{
  "overallComments": "Strong technical skills, recommend advanced training in Azure"
}
```

#### Manager Review Skills
```http
PUT    /api/manager/reviews/{reviewId}/skills/{skillId}   # Update skill rating and comments
```

**Request Body (Update Manager Rating):**
```json
{
  "managerRating": 4,
  "managerComments": "Solid React knowledge, needs more experience with performance optimization"
}
```

---

## Service Layer (Application)

### IAssessmentService Interface
```csharp
public interface IAssessmentService
{
    // Employee operations
    Task<AssessmentDto> CreateAssessmentAsync(int userId, int roleId);
    Task<AssessmentDto> GetAssessmentByIdAsync(int assessmentId, int requestingUserId);
    Task<List<AssessmentDto>> GetUserAssessmentsAsync(int userId);
    Task<AssessmentDto> UpdateAssessmentAsync(int assessmentId, int userId, UpdateAssessmentDto dto);
    Task<AssessmentDto> SubmitAssessmentAsync(int assessmentId, int userId);
    Task DeleteAssessmentAsync(int assessmentId, int userId);
    
    // Skill rating operations
    Task<AssessmentSkillDto> UpdateSkillRatingAsync(
        int assessmentId, 
        int skillId, 
        int userId, 
        UpdateSkillRatingDto dto);
}
```

### AssessmentService Implementation (Example)
```csharp
public class AssessmentService : IAssessmentService
{
    private readonly IRepository<Assessment> _assessmentRepo;
    private readonly IRepository<AssessmentSkill> _assessmentSkillRepo;
    private readonly IRepository<RoleSkill> _roleSkillRepo;
    private readonly IRepository<Skill> _skillRepo;
    private readonly IMapper _mapper;

    public async Task<AssessmentDto> CreateAssessmentAsync(int userId, int roleId)
    {
        // Validate user has role assigned
        var userRole = await _userRoleRepo.GetAsync(ur => 
            ur.UserId == userId && ur.RoleId == roleId && ur.IsActive);
        
        if (userRole == null)
        {
            throw new ValidationException($"User {userId} does not have role {roleId} assigned");
        }

        // Create assessment
        var assessment = new Assessment
        {
            UserId = userId,
            RoleId = roleId,
            Status = AssessmentStatus.Draft,
            CreatedDate = DateTime.UtcNow
        };

        await _assessmentRepo.AddAsync(assessment);

        // Create assessment skills (from role skills)
        var roleSkills = await _roleSkillRepo.GetAllAsync(rs => rs.RoleId == roleId);
        var assessmentSkills = roleSkills.Select(rs => new AssessmentSkill
        {
            AssessmentId = assessment.AssessmentId,
            SkillId = rs.SkillId,
            SelfRating = null,  // Not yet rated
            EmployeeComments = null
        }).ToList();

        await _assessmentSkillRepo.AddRangeAsync(assessmentSkills);

        return _mapper.Map<AssessmentDto>(assessment);
    }

    public async Task<AssessmentDto> SubmitAssessmentAsync(int assessmentId, int userId)
    {
        var assessment = await _assessmentRepo.GetByIdAsync(assessmentId);

        // Validation
        if (assessment == null)
            throw new NotFoundException($"Assessment {assessmentId} not found");

        if (assessment.UserId != userId)
            throw new UnauthorizedException("Cannot submit assessment for another user");

        if (assessment.Status != AssessmentStatus.Draft)
            throw new InvalidOperationException($"Cannot submit assessment in {assessment.Status} status");

        // Check all mandatory skills are rated
        var assessmentSkills = await _assessmentSkillRepo
            .GetAllAsync(ask => ask.AssessmentId == assessmentId);
        
        var roleSkills = await _roleSkillRepo
            .GetAllAsync(rs => rs.RoleId == assessment.RoleId);

        var mandatorySkills = roleSkills.Where(rs => rs.IsMandatory).Select(rs => rs.SkillId);
        var ratedSkills = assessmentSkills.Where(ask => ask.SelfRating.HasValue).Select(ask => ask.SkillId);
        var missingSkills = mandatorySkills.Except(ratedSkills);

        if (missingSkills.Any())
        {
            var skillNames = await _skillRepo.GetAllAsync(s => missingSkills.Contains(s.SkillId));
            throw new ValidationException($"Missing ratings for mandatory skills: {string.Join(", ", skillNames.Select(s => s.Name))}");
        }

        // Submit
        assessment.Status = AssessmentStatus.Submitted;
        assessment.SubmittedDate = DateTime.UtcNow;
        await _assessmentRepo.UpdateAsync(assessment);

        // TODO: Send notification to manager and co-manager

        return _mapper.Map<AssessmentDto>(assessment);
    }

    public async Task<AssessmentSkillDto> UpdateSkillRatingAsync(
        int assessmentId, 
        int skillId, 
        int userId, 
        UpdateSkillRatingDto dto)
    {
        // Get assessment
        var assessment = await _assessmentRepo.GetByIdAsync(assessmentId);
        
        if (assessment == null)
            throw new NotFoundException($"Assessment {assessmentId} not found");

        if (assessment.UserId != userId)
            throw new UnauthorizedException("Cannot update assessment for another user");

        if (assessment.Status != AssessmentStatus.Draft)
            throw new InvalidOperationException("Cannot update submitted assessment");

        // Get skill to validate rating scale
        var skill = await _skillRepo.GetByIdAsync(skillId);
        if (skill == null)
            throw new NotFoundException($"Skill {skillId} not found");

        // Validate rating
        if (dto.SelfRating < 1 || dto.SelfRating > skill.RatingScaleMax)
        {
            throw new ValidationException(
                $"Self-rating must be between 1 and {skill.RatingScaleMax} for skill '{skill.Name}'");
        }

        // Update assessment skill
        var assessmentSkill = await _assessmentSkillRepo
            .GetAsync(ask => ask.AssessmentId == assessmentId && ask.SkillId == skillId);

        if (assessmentSkill == null)
            throw new NotFoundException($"Skill {skillId} not found in assessment");

        assessmentSkill.SelfRating = dto.SelfRating;
        assessmentSkill.EmployeeComments = dto.EmployeeComments;
        assessmentSkill.ModifiedDate = DateTime.UtcNow;

        await _assessmentSkillRepo.UpdateAsync(assessmentSkill);

        return _mapper.Map<AssessmentSkillDto>(assessmentSkill);
    }
}
```

---

### IManagerReviewService Interface
```csharp
public interface IManagerReviewService
{
    // Manager operations
    Task<List<AssessmentDto>> GetPendingReviewsAsync(int managerId);
    Task<List<UserDto>> GetDirectReportsAsync(int managerId);
    Task<ManagerReviewDto> CreateReviewAsync(int assessmentId, int managerId);
    Task<ManagerReviewDto> GetReviewByIdAsync(int reviewId, int managerId);
    Task<ManagerReviewDto> UpdateReviewAsync(int reviewId, int managerId, UpdateReviewDto dto);
    Task<ManagerReviewDto> SubmitReviewAsync(int reviewId, int managerId);
    
    // Skill rating operations
    Task<ManagerReviewSkillDto> UpdateSkillRatingAsync(
        int reviewId, 
        int skillId, 
        int managerId, 
        UpdateManagerRatingDto dto);
}
```

### ManagerReviewService Implementation (Excerpt)
```csharp
public class ManagerReviewService : IManagerReviewService
{
    public async Task<List<AssessmentDto>> GetPendingReviewsAsync(int managerId)
    {
        // Access control: Only direct reports (primary + co-manager)
        var assessments = await _assessmentRepo.GetAllAsync(a => 
            (a.User.ManagerId == managerId || a.User.CoManagerId == managerId)
            && a.Status == AssessmentStatus.Submitted);

        return _mapper.Map<List<AssessmentDto>>(assessments);
    }

    public async Task<List<UserDto>> GetDirectReportsAsync(int managerId)
    {
        // Access control: Only direct reports (primary + co-manager)
        var users = await _userRepo.GetAllAsync(u => 
            u.ManagerId == managerId || u.CoManagerId == managerId);

        return _mapper.Map<List<UserDto>>(users);
    }

    public async Task<ManagerReviewDto> CreateReviewAsync(int assessmentId, int managerId)
    {
        var assessment = await _assessmentRepo.GetByIdAsync(assessmentId);

        // Validation
        if (assessment == null)
            throw new NotFoundException($"Assessment {assessmentId} not found");

        // Access control: Check manager relationship
        var employee = await _userRepo.GetByIdAsync(assessment.UserId);
        if (employee.ManagerId != managerId && employee.CoManagerId != managerId)
        {
            throw new UnauthorizedException("Cannot review assessment for non-direct report");
        }

        if (assessment.Status != AssessmentStatus.Submitted)
            throw new InvalidOperationException("Can only review submitted assessments");

        // Check if manager already reviewed
        var existingReview = await _managerReviewRepo.GetAsync(mr => 
            mr.AssessmentId == assessmentId && mr.ManagerId == managerId);
        
        if (existingReview != null)
            throw new InvalidOperationException("Manager already reviewed this assessment");

        // Create review
        var review = new ManagerReview
        {
            AssessmentId = assessmentId,
            ManagerId = managerId,
            Status = ReviewStatus.InProgress,
            CreatedDate = DateTime.UtcNow
        };

        await _managerReviewRepo.AddAsync(review);

        // Create review skills (copy from assessment skills)
        var assessmentSkills = await _assessmentSkillRepo
            .GetAllAsync(ask => ask.AssessmentId == assessmentId);

        var reviewSkills = assessmentSkills.Select(ask => new ManagerReviewSkill
        {
            ManagerReviewId = review.ManagerReviewId,
            SkillId = ask.SkillId,
            ManagerRating = null,  // Not yet rated
            ManagerComments = null
        }).ToList();

        await _managerReviewSkillRepo.AddRangeAsync(reviewSkills);

        // Update assessment status
        assessment.Status = AssessmentStatus.UnderReview;
        await _assessmentRepo.UpdateAsync(assessment);

        return _mapper.Map<ManagerReviewDto>(review);
    }
}
```

---

## Validation (FluentValidation)

### CreateAssessmentValidator
```csharp
public class CreateAssessmentValidator : AbstractValidator<CreateAssessmentDto>
{
    public CreateAssessmentValidator(IRepository<UserRole> userRoleRepo)
    {
        RuleFor(x => x.RoleId)
            .GreaterThan(0).WithMessage("RoleId must be greater than 0")
            .MustAsync(async (dto, roleId, cancellation) =>
            {
                var userRole = await userRoleRepo.GetAsync(ur => 
                    ur.UserId == dto.UserId && ur.RoleId == roleId && ur.IsActive);
                return userRole != null;
            })
            .WithMessage("User does not have this role assigned");
    }
}
```

### UpdateSkillRatingValidator
```csharp
public class UpdateSkillRatingValidator : AbstractValidator<UpdateSkillRatingDto>
{
    public UpdateSkillRatingValidator(IRepository<Skill> skillRepo)
    {
        RuleFor(x => x.SelfRating)
            .GreaterThan(0).WithMessage("Rating must be at least 1")
            .MustAsync(async (dto, rating, cancellation) =>
            {
                var skill = await skillRepo.GetByIdAsync(dto.SkillId);
                return skill != null && rating <= skill.RatingScaleMax;
            })
            .WithMessage((dto, rating) => 
                $"Rating must not exceed skill's maximum scale");

        RuleFor(x => x.EmployeeComments)
            .MaximumLength(2000).WithMessage("Comments must not exceed 2000 characters");
    }
}
```

---

## AutoMapper Profiles

### AssessmentProfile
```csharp
public class AssessmentProfile : Profile
{
    public AssessmentProfile()
    {
        CreateMap<Assessment, AssessmentDto>()
            .ForMember(dest => dest.RoleName, opt => opt.MapFrom(src => src.Role.Name))
            .ForMember(dest => dest.SkillCount, opt => opt.MapFrom(src => src.AssessmentSkills.Count))
            .ForMember(dest => dest.RatedSkillCount, opt => opt.MapFrom(src => 
                src.AssessmentSkills.Count(ask => ask.SelfRating.HasValue)));

        CreateMap<AssessmentSkill, AssessmentSkillDto>()
            .ForMember(dest => dest.SkillName, opt => opt.MapFrom(src => src.Skill.Name))
            .ForMember(dest => dest.RatingScaleMax, opt => opt.MapFrom(src => src.Skill.RatingScaleMax));

        CreateMap<ManagerReview, ManagerReviewDto>()
            .ForMember(dest => dest.ManagerName, opt => opt.MapFrom(src => 
                $"{src.Manager.FirstName} {src.Manager.LastName}"))
            .ForMember(dest => dest.EmployeeName, opt => opt.MapFrom(src => 
                $"{src.Assessment.User.FirstName} {src.Assessment.User.LastName}"));
    }
}
```

---

## Exception Handling Middleware

### ExceptionHandlingMiddleware
```csharp
public class ExceptionHandlingMiddleware
{
    private readonly RequestDelegate _next;
    private readonly ILogger<ExceptionHandlingMiddleware> _logger;

    public async Task InvokeAsync(HttpContext context)
    {
        try
        {
            await _next(context);
        }
        catch (NotFoundException ex)
        {
            await HandleExceptionAsync(context, ex, HttpStatusCode.NotFound, "RESOURCE_NOT_FOUND");
        }
        catch (UnauthorizedException ex)
        {
            await HandleExceptionAsync(context, ex, HttpStatusCode.Forbidden, "UNAUTHORIZED_ACCESS");
        }
        catch (ValidationException ex)
        {
            await HandleValidationExceptionAsync(context, ex);
        }
        catch (Exception ex)
        {
            _logger.LogError(ex, "Unhandled exception occurred");
            await HandleExceptionAsync(context, ex, HttpStatusCode.InternalServerError, "INTERNAL_ERROR");
        }
    }

    private static async Task HandleExceptionAsync(
        HttpContext context, 
        Exception exception, 
        HttpStatusCode statusCode, 
        string errorCode)
    {
        context.Response.ContentType = "application/json";
        context.Response.StatusCode = (int)statusCode;

        var response = new
        {
            success = false,
            error = new
            {
                code = errorCode,
                message = exception.Message
            },
            meta = new
            {
                timestamp = DateTime.UtcNow,
                requestId = context.TraceIdentifier
            }
        };

        await context.Response.WriteAsJsonAsync(response);
    }

    private static async Task HandleValidationExceptionAsync(HttpContext context, ValidationException exception)
    {
        context.Response.ContentType = "application/json";
        context.Response.StatusCode = (int)HttpStatusCode.BadRequest;

        var errors = exception.Errors.Select(e => new
        {
            field = e.PropertyName,
            issue = e.ErrorMessage
        }).ToList();

        var response = new
        {
            success = false,
            error = new
            {
                code = "VALIDATION_ERROR",
                message = "One or more validation errors occurred",
                details = errors
            },
            meta = new
            {
                timestamp = DateTime.UtcNow,
                requestId = context.TraceIdentifier
            }
        };

        await context.Response.WriteAsJsonAsync(response);
    }
}
```

---

## Authentication & Authorization

### Authentication Middleware (Placeholder)
```csharp
public class AuthenticationMiddleware
{
    private readonly RequestDelegate _next;

    public async Task InvokeAsync(HttpContext context)
    {
        // TODO: Implement JWT/OAuth authentication
        // For now, extract userId from header (development only)
        if (context.Request.Headers.TryGetValue("X-User-Id", out var userIdHeader))
        {
            if (int.TryParse(userIdHeader, out int userId))
            {
                context.Items["UserId"] = userId;
            }
        }

        await _next(context);
    }
}
```

### Authorization Helper
```csharp
public interface IAuthorizationHelper
{
    Task<bool> CanAccessAssessmentAsync(int userId, int assessmentId);
    Task<bool> CanReviewAssessmentAsync(int managerId, int assessmentId);
}

public class AuthorizationHelper : IAuthorizationHelper
{
    private readonly IRepository<Assessment> _assessmentRepo;
    private readonly IRepository<User> _userRepo;

    public async Task<bool> CanAccessAssessmentAsync(int userId, int assessmentId)
    {
        var assessment = await _assessmentRepo.GetByIdAsync(assessmentId);
        return assessment != null && assessment.UserId == userId;
    }

    public async Task<bool> CanReviewAssessmentAsync(int managerId, int assessmentId)
    {
        var assessment = await _assessmentRepo.GetByIdAsync(assessmentId);
        if (assessment == null) return false;

        var employee = await _userRepo.GetByIdAsync(assessment.UserId);
        return employee.ManagerId == managerId || employee.CoManagerId == managerId;
    }
}
```

---

## Testing Strategy

### Unit Tests (xUnit + Moq)
```csharp
public class AssessmentServiceTests
{
    private readonly Mock<IRepository<Assessment>> _assessmentRepoMock;
    private readonly Mock<IRepository<AssessmentSkill>> _assessmentSkillRepoMock;
    private readonly Mock<IRepository<Skill>> _skillRepoMock;
    private readonly Mock<IMapper> _mapperMock;
    private readonly AssessmentService _sut;

    public AssessmentServiceTests()
    {
        _assessmentRepoMock = new Mock<IRepository<Assessment>>();
        _assessmentSkillRepoMock = new Mock<IRepository<AssessmentSkill>>();
        _skillRepoMock = new Mock<IRepository<Skill>>();
        _mapperMock = new Mock<IMapper>();
        
        _sut = new AssessmentService(
            _assessmentRepoMock.Object,
            _assessmentSkillRepoMock.Object,
            _skillRepoMock.Object,
            _mapperMock.Object
        );
    }

    [Fact]
    public async Task SubmitAssessment_WithValidData_ShouldChangeStatusToSubmitted()
    {
        // Arrange
        var assessment = new Assessment
        {
            AssessmentId = 1,
            UserId = 100,
            Status = AssessmentStatus.Draft
        };

        _assessmentRepoMock.Setup(r => r.GetByIdAsync(1))
            .ReturnsAsync(assessment);

        // Mock mandatory skills check
        _assessmentSkillRepoMock.Setup(r => r.GetAllAsync(It.IsAny<Expression<Func<AssessmentSkill, bool>>>()))
            .ReturnsAsync(new List<AssessmentSkill>
            {
                new AssessmentSkill { SkillId = 1, SelfRating = 4 }
            });

        _roleSkillRepoMock.Setup(r => r.GetAllAsync(It.IsAny<Expression<Func<RoleSkill, bool>>>()))
            .ReturnsAsync(new List<RoleSkill>
            {
                new RoleSkill { SkillId = 1, IsMandatory = true }
            });

        // Act
        await _sut.SubmitAssessmentAsync(1, 100);

        // Assert
        assessment.Status.Should().Be(AssessmentStatus.Submitted);
        assessment.SubmittedDate.Should().NotBeNull();
        _assessmentRepoMock.Verify(r => r.UpdateAsync(assessment), Times.Once);
    }

    [Fact]
    public async Task SubmitAssessment_WhenNotOwner_ShouldThrowUnauthorizedException()
    {
        // Arrange
        var assessment = new Assessment
        {
            AssessmentId = 1,
            UserId = 100,
            Status = AssessmentStatus.Draft
        };

        _assessmentRepoMock.Setup(r => r.GetByIdAsync(1))
            .ReturnsAsync(assessment);

        // Act & Assert
        await _sut.Invoking(s => s.SubmitAssessmentAsync(1, 999))
            .Should().ThrowAsync<UnauthorizedException>()
            .WithMessage("Cannot submit assessment for another user");
    }
}
```

### Integration Tests
```csharp
public class AssessmentControllerIntegrationTests : IClassFixture<WebApplicationFactory<Program>>
{
    private readonly HttpClient _client;

    public AssessmentControllerIntegrationTests(WebApplicationFactory<Program> factory)
    {
        _client = factory.CreateClient();
        _client.DefaultRequestHeaders.Add("X-User-Id", "100");
    }

    [Fact]
    public async Task CreateAssessment_WithValidData_ShouldReturn201Created()
    {
        // Arrange
        var request = new
        {
            roleId = 1
        };

        // Act
        var response = await _client.PostAsJsonAsync("/api/assessments", request);

        // Assert
        response.StatusCode.Should().Be(HttpStatusCode.Created);
        var content = await response.Content.ReadAsStringAsync();
        content.Should().Contain("\"success\":true");
    }
}
```

---

## Performance Optimization

### Caching Strategy (Future)
```csharp
public interface ICacheService
{
    Task<T> GetOrSetAsync<T>(string key, Func<Task<T>> factory, TimeSpan expiration);
    Task RemoveAsync(string key);
}

// Example usage in service
public async Task<List<SkillDto>> GetSkillsByProductAsync(int productId)
{
    var cacheKey = $"skills:product:{productId}";
    return await _cache.GetOrSetAsync(cacheKey, async () =>
    {
        var skills = await _skillRepo.GetAllAsync(s => s.ProductId == productId);
        return _mapper.Map<List<SkillDto>>(skills);
    }, TimeSpan.FromMinutes(15));
}
```

### Bulk Operations
```csharp
// BAD: Multiple database calls
foreach (var skill in skills)
{
    await _assessmentSkillRepo.AddAsync(new AssessmentSkill { ... });
}

// GOOD: Single database call
var assessmentSkills = skills.Select(s => new AssessmentSkill { ... }).ToList();
await _assessmentSkillRepo.AddRangeAsync(assessmentSkills);
```

---

## Logging Standards

### Structured Logging (Serilog)
```csharp
_logger.LogInformation(
    "Assessment {AssessmentId} submitted by user {UserId} at {Timestamp}",
    assessmentId,
    userId,
    DateTime.UtcNow
);

_logger.LogWarning(
    "User {UserId} attempted to access assessment {AssessmentId} without permission",
    userId,
    assessmentId
);

_logger.LogError(
    exception,
    "Failed to submit assessment {AssessmentId} for user {UserId}",
    assessmentId,
    userId
);
```

---

## API Documentation (Swagger)

### Swagger Configuration
```csharp
builder.Services.AddSwaggerGen(options =>
{
    options.SwaggerDoc("v1", new OpenApiInfo
    {
        Title = "Skills Central API",
        Version = "v1",
        Description = "Enterprise skills assessment platform API"
    });

    options.AddSecurityDefinition("Bearer", new OpenApiSecurityScheme
    {
        Description = "JWT Authorization header using the Bearer scheme",
        Name = "Authorization",
        In = ParameterLocation.Header,
        Type = SecuritySchemeType.Http,
        Scheme = "bearer"
    });

    // Include XML comments
    var xmlFile = $"{Assembly.GetExecutingAssembly().GetName().Name}.xml";
    var xmlPath = Path.Combine(AppContext.BaseDirectory, xmlFile);
    options.IncludeXmlComments(xmlPath);
});
```

### XML Documentation Example
```csharp
/// <summary>
/// Creates a new assessment for the specified role
/// </summary>
/// <param name="request">Assessment creation request containing roleId</param>
/// <returns>Newly created assessment</returns>
/// <response code="201">Assessment created successfully</response>
/// <response code="400">Invalid request (validation error)</response>
/// <response code="401">User not authenticated</response>
/// <response code="403">User does not have specified role assigned</response>
[HttpPost]
[ProducesResponseType(typeof(AssessmentDto), StatusCodes.Status201Created)]
[ProducesResponseType(StatusCodes.Status400BadRequest)]
public async Task<IActionResult> CreateAssessment([FromBody] CreateAssessmentDto request)
{
    // Implementation
}
```

---

**End of Backend Context**

*Only reference this document when working on backend API, services, or business logic.*
